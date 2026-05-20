#!/usr/bin/env python3
"""Post a Slack message when a merged PR adds or substantively updates a skill."""

import json
import os
import subprocess
import sys

import anthropic
import requests

MODEL = "claude-sonnet-4-6"


def sh(cmd: list[str]) -> str:
    return subprocess.check_output(cmd, text=True)


def changed_skill_files(base: str, head: str) -> dict[str, str]:
    raw = sh([
        "git", "diff",
        "--name-status",
        "--no-renames",
        f"{base}..{head}",
    ])
    out: dict[str, str] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split("\t")
        if len(parts) != 2:
            continue
        status, path = parts
        if status not in ("A", "M"):
            continue
        if not path.endswith("/SKILL.md") or path.count("/") != 1:
            continue
        out[path] = status
    return out


def file_at(path: str, ref: str) -> str:
    try:
        return sh(["git", "show", f"{ref}:{path}"])
    except subprocess.CalledProcessError:
        return ""


def diff_for(path: str, base: str, head: str) -> str:
    return sh(["git", "diff", base, head, "--", path])


def build_context(base: str, head: str) -> str:
    changes = changed_skill_files(base, head)
    if not changes:
        return ""
    blocks = []
    for path, status in sorted(changes.items()):
        skill = path.split("/")[0]
        if status == "A":
            blocks.append(
                f"## NEW SKILL: {skill}\n\nFull SKILL.md:\n\n{file_at(path, head)}"
            )
        else:
            blocks.append(
                f"## MODIFIED SKILL: {skill}\n\n"
                f"Diff:\n\n{diff_for(path, base, head)}\n\n"
                f"Current SKILL.md:\n\n{file_at(path, head)}"
            )
    return "\n\n---\n\n".join(blocks)


PROMPT_TEMPLATE = """A pull request just merged into the design-responsibilities-skills repo. Decide whether it's worth announcing to product designers in Slack.

Rules:
- NEW skills: always include.
- MODIFIED skills: include only if the change is substantive — frontmatter description change, new sections, behavior/trigger/usage shifts, meaningful new guidance. Skip typo fixes, formatting-only changes, whitespace, internal cleanup.

If after filtering nothing is worth posting, return EXACTLY this JSON: {{"post": false}}

Otherwise return JSON of the form:
{{"post": true, "blocks": [{{"type": "new" or "updated", "skill": "skill-name", "summary": "one sentence on what it does (or what changed), then one sentence on why this matters for a product designer"}}]}}

Rules for the summary:
- Plain natural language, no engineering jargon
- Ground it in what's actually in the SKILL.md
- Designer-relevance line should be concrete (not "this helps designers be more efficient")
- Keep each summary under ~40 words

Here are the changes from the merged PR:

---

{context}

---

Respond ONLY with the JSON. No prose, no markdown fences."""


def ask_claude(context: str, api_key: str) -> dict:
    client = anthropic.Anthropic(api_key=api_key)
    msg = client.messages.create(
        model=MODEL,
        max_tokens=2000,
        messages=[{"role": "user", "content": PROMPT_TEMPLATE.format(context=context)}],
    )
    text = msg.content[0].text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1].rsplit("```", 1)[0]
    return json.loads(text)


def format_slack(payload: dict, pr_number: str, pr_title: str, pr_url: str) -> str:
    header = f"*Skills update — <{pr_url}|PR #{pr_number}: {pr_title}>*"
    lines = [header, ""]
    for b in payload["blocks"]:
        label = "*New:*" if b["type"] == "new" else "*Updated:*"
        lines.append(f"• {label} `{b['skill']}` — {b['summary']}")
    return "\n".join(lines)


def post_to_slack(webhook_url: str, text: str) -> None:
    r = requests.post(webhook_url, json={"text": text}, timeout=10)
    r.raise_for_status()


def main() -> int:
    env = os.environ
    required = ["ANTHROPIC_API_KEY", "SLACK_WEBHOOK_URL", "BASE_SHA", "HEAD_SHA", "PR_NUMBER", "PR_TITLE", "PR_URL"]
    missing = [k for k in required if not env.get(k)]
    if missing:
        print(f"Missing env vars: {missing}", file=sys.stderr)
        return 1

    context = build_context(env["BASE_SHA"], env["HEAD_SHA"])
    if not context:
        print("No SKILL.md changes in this PR. Nothing to post.")
        return 0

    result = ask_claude(context, env["ANTHROPIC_API_KEY"])
    if not result.get("post"):
        print("Changes classified as trivial. Nothing to post.")
        return 0

    text = format_slack(result, env["PR_NUMBER"], env["PR_TITLE"], env["PR_URL"])
    print(f"Posting to Slack:\n{text}")
    post_to_slack(env["SLACK_WEBHOOK_URL"], text)
    print("Posted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
