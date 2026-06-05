#!/usr/bin/env python3
"""
Drift check: make sure every skill folder is listed in the README.

A "skill" is any top-level folder that contains a SKILL.md. This script
confirms each one is referenced in two places in README.md:

  1. The Skills table        -> a link like [name](name/SKILL.md)
  2. The symlink instructions -> a line mentioning ~/.claude/skills/name

It also flags the reverse problem: a README entry that points to a skill
folder which no longer exists.

The check only reads files. It never edits the README -- you write the
one-line blurb by hand; this just guarantees nothing gets left off the list.

Exit code 0 = everything lines up. Exit code 1 = something needs fixing,
with a plain-English explanation of what.
"""

import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
README = REPO_ROOT / "README.md"


def find_skill_folders():
    """Top-level folders that contain a SKILL.md, sorted by name."""
    skills = []
    for child in sorted(REPO_ROOT.iterdir()):
        if child.is_dir() and (child / "SKILL.md").is_file():
            skills.append(child.name)
    return skills


def main():
    if not README.is_file():
        print("ERROR: README.md not found at repo root.")
        return 1

    readme = README.read_text(encoding="utf-8")
    skills = find_skill_folders()

    if not skills:
        print("ERROR: no skill folders found (a skill folder contains a SKILL.md).")
        return 1

    missing_from_table = []
    missing_from_symlinks = []

    for name in skills:
        # 1. Listed in the Skills table as a link to its SKILL.md
        if f"]({name}/SKILL.md)" not in readme:
            missing_from_table.append(name)
        # 2. Listed in the symlink / install instructions
        if f"~/.claude/skills/{name}" not in readme:
            missing_from_symlinks.append(name)

    # Reverse check: README points to a skill folder that doesn't exist.
    import re
    referenced = set(re.findall(r"\]\(([\w-]+)/SKILL\.md\)", readme))
    stale = sorted(referenced - set(skills))

    problems = missing_from_table or missing_from_symlinks or stale

    if not problems:
        print(f"OK: all {len(skills)} skill(s) are listed in README.md.")
        print("    " + ", ".join(skills))
        return 0

    print("README.md is out of sync with the skill folders.\n")

    if missing_from_table:
        print("Missing from the Skills table:")
        for name in missing_from_table:
            print(f"  - {name}")
        print(
            "  Fix: add a row to the Skills table, e.g.\n"
            f"  | [{missing_from_table[0]}]({missing_from_table[0]}/SKILL.md) "
            "| <one-line description of what it does> |\n"
        )

    if missing_from_symlinks:
        print("Missing from the symlink / install instructions:")
        for name in missing_from_symlinks:
            print(f"  - {name}")
        print(
            "  Fix: add a line to the install block, e.g.\n"
            f'  ln -s "$(pwd)/{missing_from_symlinks[0]}" '
            f"~/.claude/skills/{missing_from_symlinks[0]}\n"
        )

    if stale:
        print("Listed in README but the folder no longer exists:")
        for name in stale:
            print(f"  - {name}")
        print("  Fix: remove its row and symlink line from README.md, "
              "or restore the folder.\n")

    return 1


if __name__ == "__main__":
    sys.exit(main())
