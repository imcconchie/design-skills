# Weekly Update

Run one command, glance at a draft, done — your weekly update lands in the team's shared, on-brand Google Slides deck that the lead presents to leadership. No more hand-collecting everyone's status.

## What it does

When you run it, the skill:
1. **Gathers** your week from your own tools — past Claude sessions, your Linear issues, Figma files.
2. **Drafts** a one-slide update, leading with visuals (a screenshot or Figma frame) and falling back to text.
3. **Shows you the draft** to review.
4. **Posts** it into the shared deck — picking the right on-brand template and dropping your update into this week's section.

## One-time setup

1. **Get the skill.** Clone this repo (or `git pull` if you already have it), then symlink it into your Claude skills folder:
   ```bash
   ln -s "$(pwd)/weekly-update" ~/.claude/skills/weekly-update
   ```
2. **Connect your tools** in Claude: Google Slides + Google Drive, Linear, and Figma. (This is the part most likely to need a reconnect — if a run says a tool isn't connected, re-authorize it in your connector settings.)
3. **Be in the roster.** Open `config.json` and make sure there's a line for you under `members` with your name, work email, role (`designer` or `manager`), and timezone. If you're not listed, add yourself.

The deck everyone posts to is already set in `config.json`, so there's nothing to configure there.

## How to run

In Claude Code (or Cowork), say **`/weekly-update`** — or just "put together my weekly update." Then glance at the draft it shows you.

- **Designers:** it posts after a quick look.
- **Managers:** it shows a full preview and posts **nothing** until you approve (your work tends to be more sensitive).

Either way, you can edit the draft before it goes in, and you'll get a link to the deck when it's done.

## Good to know

- **It leads with images.** If you have a screenshot or Figma frame, it'll feature it. No visuals that week? It uses a clean text layout.
- **Run it early if you'll be out.** Heading off Thursday? Run it Wednesday and edit your slide. You can lock it so nothing changes it later.
- **Re-running is safe.** It won't overwrite edits you made by hand in the deck — it asks first.
- **Adding an image from a screenshot** needs the image saved to Drive first; Figma frames and prototype screenshots are the smoothest sources. (Capturing a browser/doc screenshot via Claude is blocked by org policy, so for those, drop the image in when it asks.)

## How it's built (for maintainers)

- `SKILL.md` — the main flow: gather → draft → review → post.
- `config.json` — the shared deck pointer + team roster (names, emails, roles, timezones).
- `references/template-rules.md` — how it picks a template and fills it (by hidden tags on each slide), the week layout, image masking, and styling rules.
- `references/slides-recipes.md` — the exact Google Slides API calls.
- `references/gathering.md` — how it pulls your week from each source.
- `references/brand.md` — the brand palette, type, and layouts.

The shared deck holds a **library of template slides** (behind a "Templates — do not present" divider). The skill copies and fills those — so to change how updates look, edit the templates in the deck, not the skill.
