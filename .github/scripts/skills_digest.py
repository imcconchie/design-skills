#!/usr/bin/env python3
"""Post to Slack when a merged PR adds or substantively updates a skill."""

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


def resolve_base(tag: str, fallback: str, head: str) -> str:
    """Where the last digest left off. Normally the marker tag, which points at
    the commit the previous run announced; we diff from there to HEAD so a whole
    burst of merges is covered in one post.

    If the marker is missing (first run ever, or it was deleted) DON'T fall back
    to just the triggering PR's base — in a burst, every run but the last is
    cancelled mid-wait before it can write the marker, so the survivor would
    find no marker and silently drop every other PR in the burst. Instead sweep
    up everything merged in the last hour, comfortably wider than the 15-minute
    debounce window. Worst case that re-announces something; far better than
    dropping a real skill change."""
    if tag:
        probe = subprocess.run(
            ["git", "rev-parse", "--verify", f"refs/tags/{tag}^{{commit}}"],
            capture_output=True, text=True,
        )
        if probe.returncode == 0:
            return probe.stdout.strip()
    window = subprocess.run(
        ["git", "rev-list", "-1", "--before=60 minutes ago", head or "HEAD"],
        capture_output=True, text=True,
    )
    if window.returncode == 0 and window.stdout.strip():
        return window.stdout.strip()
    return fallback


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

Rules for filtering:
- NEW skills (file was added): always include.
- MODIFIED skills (file was changed): include only if the change is substantive — frontmatter description change, new sections, behavior/trigger/usage shifts, meaningful new guidance. Skip typo fixes, formatting-only changes, whitespace, internal cleanup.

If after filtering nothing is worth posting, return EXACTLY: {{"post": false}}

Otherwise return JSON of the form:

{{"post": true, "blocks": [
  // For each new skill, an object like:
  {{"type": "new", "skill": "skill-name", "summary": "ONE paragraph (~30-40 words) covering both what the skill does AND why it's valuable to a product designer. Concrete and specific, not generic."}},
  // For each substantively-updated skill, an object like:
  {{"type": "updated", "skill": "skill-name", "what_it_is": "ONE sentence (~20 words) evergreen identity — what this skill is and why a designer would reach for it. Written for someone who has NEVER tried it. Based on the CURRENT SKILL.md.", "whats_new": "ONE sentence (~20 words) on what this update specifically adds. Based on the diff. Concrete and specific."}}
]}}

Writing rules:
- Emit at most ONE block per skill. If a skill was touched by several changes, combine them into a single block (one "whats_new" covering all of it) rather than repeating the skill.
- Plain natural language, no engineering jargon
- Ground everything in what's actually in the SKILL.md (and diff, for updates)
- "Why it matters" language must be concrete (not "helps designers be more efficient" — say what it actually does for them)
- For updated skills, the "what_it_is" line should make a designer who's never used the skill want to try it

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


def join_sentences(parts: list[str]) -> str:
    """Combine several update notes into one flowing line — each as its own
    sentence, so multiple updates to a skill read as continuous prose rather
    than a punctuation pile-up."""
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if p[-1] not in ".!?":
            p += "."
        out.append(p)
    return " ".join(out)


def format_slack(payload: dict, repo_url: str, pin_url: str) -> str:
    # Group blocks by skill so a skill touched by several merges in one window
    # shows up once, with its updates combined onto a single line — not a
    # repeated header per change.
    order: list[str] = []
    grouped: dict[str, dict] = {}
    for b in payload["blocks"]:
        skill = b["skill"]
        if skill not in grouped:
            order.append(skill)
            grouped[skill] = {"new": [], "whats_new": [], "what_it_is": ""}
        g = grouped[skill]
        if b["type"] == "new":
            g["new"].append(b["summary"])
        else:
            if b.get("whats_new"):
                g["whats_new"].append(b["whats_new"])
            if not g["what_it_is"] and b.get("what_it_is"):
                g["what_it_is"] = b["what_it_is"]

    lines = ["*Design Skills update*", ""]
    for i, skill in enumerate(order):
        if i > 0:
            lines.append("")
        g = grouped[skill]
        skill_link = f"<{repo_url}/tree/main/{skill}|`{skill}`>"
        if g["new"]:
            # A brand-new skill trumps any same-window update noise for it.
            lines.append(f"✨ *New:* {skill_link}")
            lines.append(" ".join(g["new"]))
        else:
            lines.append(f"🔄 *Updated:* {skill_link}")
            lines.append(f"_What it is:_ {g['what_it_is']}")
            lines.append(f"_What's new:_ {join_sentences(g['whats_new'])}")
    if pin_url:
        lines.append("")
        lines.append(f"_New here? See the <{pin_url}|pinned post> for how to install._")
    return "\n".join(lines)


def post_to_slack(webhook_url: str, text: str) -> None:
    r = requests.post(webhook_url, json={"text": text}, timeout=10)
    r.raise_for_status()


def env_clean(name: str, default: str = "") -> str:
    """Read an env var and strip whitespace. GitHub Secrets sometimes carry a
    trailing newline from pasted values, which corrupts HTTP headers and URLs."""
    return os.environ.get(name, default).strip()


def main() -> int:
    required = ["ANTHROPIC_API_KEY", "SLACK_WEBHOOK_URL", "HEAD_SHA", "REPO_URL"]
    values = {k: env_clean(k) for k in required}
    missing = [k for k, v in values.items() if not v]
    if missing:
        print(f"Missing env vars: {missing}", file=sys.stderr)
        return 1

    base = resolve_base(env_clean("STATE_TAG"), env_clean("FALLBACK_BASE_SHA"), values["HEAD_SHA"])
    if not base:
        print("No base to diff from (no marker tag and no fallback). Nothing to post.")
        return 0

    context = build_context(base, values["HEAD_SHA"])
    if not context:
        print("No SKILL.md changes in this PR. Nothing to post.")
        return 0

    result = ask_claude(context, values["ANTHROPIC_API_KEY"])
    if not result.get("post"):
        print("Changes classified as trivial. Nothing to post.")
        return 0

    text = format_slack(result, values["REPO_URL"], env_clean("PIN_URL"))
    print(f"Posting to Slack:\n{text}")
    post_to_slack(values["SLACK_WEBHOOK_URL"], text)
    print("Posted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
