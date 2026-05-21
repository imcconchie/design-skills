#!/usr/bin/env python3
"""Session helpers for context-reminder.

Usage:
  session.py info    # print JSON with session_id, paths, exists flag, first user turn

The agent calls this once per invocation to get everything it needs in one shot.
"""

import json
import os
import sys
from pathlib import Path
from typing import Optional

CONTEXTS_DIR = Path.home() / ".claude" / "contexts"
PROJECTS_DIR = Path.home() / ".claude" / "projects"


def session_id() -> Optional[str]:
    return os.environ.get("CLAUDE_CODE_SESSION_ID")


def transcript_path(sid: str) -> Optional[Path]:
    """Find the .jsonl transcript for this session.

    Claude Code stores transcripts at ~/.claude/projects/<cwd-encoded>/<sid>.jsonl,
    where cwd-encoded is the working directory with `/` replaced by `-`. We don't
    know the cwd at write-time vs read-time may differ, so search by filename.
    """
    matches = list(PROJECTS_DIR.glob(f"*/{sid}.jsonl"))
    return matches[0] if matches else None


def first_user_turn(transcript: Path) -> Optional[str]:
    """Return the first human user message in the transcript (not a tool result)."""
    try:
        with transcript.open() as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if entry.get("type") != "user":
                    continue
                msg = entry.get("message")
                if not isinstance(msg, dict):
                    continue
                content = msg.get("content")
                if isinstance(content, str) and content.strip():
                    return content.strip()
    except OSError:
        return None
    return None


def info() -> dict:
    sid = session_id()
    if not sid:
        return {"error": "CLAUDE_CODE_SESSION_ID not set"}

    ctx_path = CONTEXTS_DIR / f"{sid}.md"
    html_path = CONTEXTS_DIR / f"{sid}.html"
    transcript = transcript_path(sid)
    first = first_user_turn(transcript) if transcript else None

    return {
        "session_id": sid,
        "context_path": str(ctx_path),
        "context_exists": ctx_path.exists(),
        "html_path": str(html_path),
        "transcript_path": str(transcript) if transcript else None,
        "first_user_turn": first,
    }


def main(argv):
    if len(argv) != 2 or argv[1] != "info":
        print("usage: session.py info", file=sys.stderr)
        return 2
    print(json.dumps(info(), indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
