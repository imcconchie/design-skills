#!/usr/bin/env python3
"""Post a daily digest of new and significantly-updated skills to Slack."""

import json
import os
import subprocess
import sys
from datetime import date

import anthropic
import requests

WINDOW = "25 hours ago"
MODEL = "claude-sonnet-4-6"


def sh(cmd: list[str]) -> str:
    return subprocess.check_output(cmd, text=True)


def changed_skill_files() -> dict[str, str]:
    raw = sh([
        "git", "log",
        f"--since={WINDOW}",
        "--name-status",
        "--pretty=format:",
        "--no-renames",
    ])
    seen: dict[str, str] = {}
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
        if seen.get(path) == "A":
            continue
        seen[path] = status
    return seen


def file_at(path: str, ref: str) -> str:
    try:
        return sh(["git", "show", f"{ref}:{path}"])
    except subprocess.CalledProcessError:
        return ""


def diff_for(path: str) -> str:
    base = sh(["git", "rev-list", "-n", "1", f"--before={WINDOW}", "HEAD"]).strip()
    if not base:
        return ""
    return sh(["git", "diff", base, "HEAD", "--", path])


def build_context() -> str:
    changes = changed_skill_files()
    if not changes:
        return ""
    blocks = []
    for path, status in sorted(changes.items()):
        skill = path.split("/")[0]
        if status == "A":
            blocks.append(
                f"## NEW SKILL: {skill}\n\nFull SKILL.md:\n\n{file_at(path, 'HEAD')}"
            )
        else:
            blocks.append(
                f"## MODIFIED SKILL: {skill}\n\n"
                f"Diff:\n\n{diff_for(path)}\n\n"
                f"Current SKILL.md:\n\n{file_at(path, 'HEAD')}"
            )
    return "\n\n---\n\n".join(blocks)


PROMPT_TEMPLATE = """You are writing a daily Slack digest of changes to a skills repo, for an audience of product designers.

Below is what changed in the last 25 hours. For each item, decide if it's worth posting:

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

Here are the changes:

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


def format_slack(payload: dict) -> str:
    lines = [f"*Skills update — {date.today().isoformat()}*", ""]
    for b in payload["blocks"]:
        label = "*New:*" if b["type"] == "new" else "*Updated:*"
        lines.append(f"• {label} `{b['skill']}` — {b['summary']}")
    return "\n".join(lines)


def post_to_slack(webhook_url: str, text: str) -> None:
    r = requests.post(webhook_url, json={"text": text}, timeout=10)
    r.raise_for_status()


def main() -> int:
    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    slack_webhook = os.environ.get("SLACK_WEBHOOK_URL")
    if not anthropic_key or not slack_webhook:
        print("Missing ANTHROPIC_API_KEY or SLACK_WEBHOOK_URL env var.", file=sys.stderr)
        return 1

    context = build_context()
    if not context:
        print("No SKILL.md changes in window. Nothing to post.")
        return 0

    result = ask_claude(context, anthropic_key)
    if not result.get("post"):
        print("All changes classified as trivial. Nothing to post.")
        return 0

    text = format_slack(result)
    print(f"Posting to Slack:\n{text}")
    post_to_slack(slack_webhook, text)
    print("Posted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
