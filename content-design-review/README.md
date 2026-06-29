# Content Design Review

A Claude Code skill that reviews your UI copy against Yahoo's official content design guidance and tells you what to fix.

## What it does

Give it a string, a file, or a Figma selection, and it acts as a senior Yahoo content designer: it finds the copy, figures out what kind of copy it is (button, nav label, date, error, placeholder, etc.), pulls the relevant Yahoo guidance, and returns:

- **Issues** — clear guidance violations, each with a suggested fix.
- **Review with CD** — judgment calls worth running past a content designer.

If it finds nothing wrong, it says so.

**Use it for:** in-product UI copy on Yahoo properties — buttons, nav, titles, form labels, placeholders, errors, empty states, tooltips, modals, alt text, feedback flows.

**Not for:** article/editorial body copy, headlines, or non-Yahoo product copy.

## Install

1. **Add the skill to Claude Code.** Copy this folder into your skills directory so the path looks like `~/.claude/skills/content-design-review/SKILL.md`:

   ```bash
   cp -r content-design-review ~/.claude/skills/
   ```

   (Use a project's `.claude/skills/` instead if you only want it in one repo.)

2. **Clone the guidance repo** the skill reviews against:

   ```bash
   git clone https://github.com/yahoo-central-design/yahoo-content-design-guidance.git ~/yahoo-content-design-guidance
   ```

3. **Point the skill at it.** Open `SKILL.md`, find the `## Configuration` section, and set the path to wherever you cloned it:

   ```
   GUIDANCE_REPO=~/yahoo-content-design-guidance
   ```

4. **(Optional) For Figma reviews**, connect the Figma MCP server or Figma console bridge so the skill can read your selection and post review stickies.

You'll also want the `gh` CLI logged in — the skill falls back to fetching guidance from GitHub if it can't find it locally.

## How to use

Run `/content-review` and give it copy in one of three ways:

- **A string** — `/content-review "Get started"`
- **A file** — `/content-review src/components/Banner.tsx` (it pulls out the visible strings)
- **Figma** — select your frames in Figma, then run `/content-review` with nothing after it

You'll get the review back as Issues and Review with CD. When the copy came from Figma, it'll offer to add the review as stickies next to your frames.

## Keeping guidance current

The skill checks whether your local guidance repo is behind and pulls the latest before reviewing, so you're always checking against current standards. To update manually:

```bash
git -C ~/yahoo-content-design-guidance pull
```
