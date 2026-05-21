#!/usr/bin/env python3
"""Render a context-reminder markdown file to HTML.

Usage: render.py <session-id>
Reads:  ~/.claude/contexts/<session-id>.md
Writes: ~/.claude/contexts/<session-id>.html
"""

import re
import sys
from datetime import datetime
from pathlib import Path

CONTEXTS_DIR = Path.home() / ".claude" / "contexts"
TEMPLATE_PATH = Path(__file__).resolve().parent.parent / "template.html"


def relative_time(then: datetime, now: datetime) -> str:
    delta = now - then
    secs = int(delta.total_seconds())
    if secs < 60:
        return "just now"
    if secs < 3600:
        return f"{secs // 60}m ago"
    if secs < 86400:
        return f"{secs // 3600}h ago"
    days = secs // 86400
    if days == 1:
        return "yesterday"
    if days < 7:
        return f"{days} days ago"
    return then.strftime("%b %-d")


def short_date(iso_date: str) -> str:
    try:
        return datetime.strptime(iso_date, "%Y-%m-%d").strftime("%b %-d")
    except ValueError:
        return iso_date


def parse_markdown(text: str):
    timestamp = None
    goal = "—"
    anchor = ""
    threads = []  # list of (date_str, text)

    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("_") and line.endswith("_") and len(line) > 2:
            try:
                timestamp = datetime.strptime(line.strip("_").strip(), "%Y-%m-%d %H:%M")
            except ValueError:
                pass
        elif line.startswith("## Goal"):
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and not lines[j].startswith("##"):
                goal = lines[j].strip() or "—"
        elif line.startswith("## Where you're at"):
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines) and not lines[j].startswith("##"):
                anchor = lines[j].strip()
        elif line.startswith("## Loose threads"):
            j = i + 1
            while j < len(lines):
                ln = lines[j].rstrip()
                if ln.startswith("##"):
                    break
                m = re.match(r"^-\s*\((\d{4}-\d{2}-\d{2})\)\s*(.+)$", ln)
                if m:
                    threads.append((m.group(1), m.group(2).strip()))
                j += 1
            i = j
            continue
        i += 1

    return timestamp, goal, anchor, threads


def render_threads_html(threads):
    if not threads:
        return '<div class="empty">No loose threads yet.</div>'
    items = []
    for iso, text in threads:
        safe = (text.replace("&", "&amp;")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;"))
        items.append(
            f'      <li>\n'
            f'        <span class="date">{short_date(iso)}</span>\n'
            f'        <span class="thread-text">{safe}</span>\n'
            f'      </li>'
        )
    return '<ul class="threads">\n' + "\n".join(items) + '\n    </ul>'


def main(argv):
    if len(argv) != 2:
        print("usage: render.py <session-id>", file=sys.stderr)
        return 2
    sid = argv[1]
    md_path = CONTEXTS_DIR / f"{sid}.md"
    html_path = CONTEXTS_DIR / f"{sid}.html"

    if not md_path.exists():
        print(f"no context file at {md_path}", file=sys.stderr)
        return 1

    text = md_path.read_text(encoding="utf-8")
    timestamp, goal, anchor, threads = parse_markdown(text)
    now = datetime.now()
    rel = relative_time(timestamp, now) if timestamp else "—"

    if anchor:
        anchor_text = anchor
        anchor_class = ""
    else:
        anchor_text = "Just getting started."
        anchor_class = "empty"

    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    html = (template
            .replace("{{relative_time}}", rel)
            .replace("{{goal}}", goal)
            .replace("{{anchor_class}}", anchor_class)
            .replace("{{anchor}}", anchor_text)
            .replace("{{threads_html}}", render_threads_html(threads)))

    html_path.write_text(html, encoding="utf-8")
    # Also write to index.html so the preview panel (which serves the
    # contexts directory via http.server) always shows the latest render
    # at its root URL.
    (CONTEXTS_DIR / "index.html").write_text(html, encoding="utf-8")
    print(str(html_path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
