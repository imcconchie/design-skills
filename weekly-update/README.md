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
2. **Connect your tools** in Claude: Google Slides + Google Drive, Linear, and Figma. (This is the part most likely to need a reconnect — if a run says a tool isn't connected, re-authorize it in your connector settings.) **Point Google Slides/Drive at our internal gateway, not Google's public endpoints** — otherwise they'll fail to connect. See [Troubleshooting](#troubleshooting-google-slides--drive-wont-connect) below for the exact URLs.
3. **Be in the roster.** Open `config.json` and make sure there's a line for you under `members` with your name, work email, role (`designer` or `manager`), and timezone. If you're not listed, add yourself.

The deck everyone posts to is already set in `config.json`, so there's nothing to configure there.

## How to run

In Claude Code (or Cowork), say **`/weekly-update`** — or just "put together my weekly update." Then glance at the draft it shows you.

You can run it three ways — just say which, and it'll tell you the mode it's in before it does anything:

- **"I'll write it myself"** (`manual`) — you supply the content; the skill does the deck work: template, styling, links, image, right week and squad section.
- **"Draft it and let me review"** (`review`) — it gathers and drafts, shows you everything, and posts **nothing** until you approve. Default for managers.
- **"Run the whole thing"** (`auto`) — it gathers, drafts, posts, then tells you what landed. Default for designers.

Whatever you ask for in the moment wins, so you can switch modes any run without changing settings.

Either way, you can edit the draft before it goes in, and you'll get a link to the deck when it's done.

## Good to know

- **It leads with images.** If you have a screenshot or Figma frame, it'll feature it. No visuals that week? It uses a clean text layout.
- **Run it early if you'll be out.** Heading off Thursday? Run it Wednesday and edit your slide. You can lock it so nothing changes it later.
- **Re-running is safe.** It won't overwrite edits you made by hand in the deck — it asks first.
- **Hand your links to Claude, don't paste them into the deck.** Give it the URL and it sets the right label (`View in Figma`, `View in Linear`, `Prototype`, `Readout`) and keeps it black and underlined. A link pasted straight into Google Slides comes out **blue** with whatever wording you typed. If that happens, just re-run and it repairs the colour.
- **Images — the honest state:** two things auto-place reliably. A **real image file** (a Drive image or public URL), and — new — a **Figma link that points at a specific frame**: because the URL carries the frame id, the skill renders that artboard and drops it in, even on an unattended run. So **link the actual frame, not the whole file** and you get an image for free. A bare Figma file link can't be auto-imaged — the skill asks which frame rather than guessing. **Web/Doc/GitHub screenshots** still need the Claude-in-Chrome extension. Anything unresolved keeps a placeholder rather than a stand-in.

## Troubleshooting: Google Slides / Drive won't connect

**Symptom.** Google Slides / Google Drive show `✘ failed` with **"Incompatible auth server: does not support dynamic client registration"**, and clicking Authenticate / Reconnect does nothing or fails instantly with no browser popup.

**Cause.** The connectors got pointed at Google's *public preview* endpoints (`slidesmcp.googleapis.com` / `drivemcp.googleapis.com`). Those expect you to register your own Google Cloud OAuth app — which nobody's set up — so they fail for everyone who hits them that way. Use our **internal gateway** instead; it's already wired to Yahoo SSO.

**Fix.** Remove the broken entries, re-add them pointing at the gateway, and log in:

```bash
claude mcp remove Google-Slides
claude mcp remove Google-Drive
claude mcp add --transport http Google-Slides https://mcp-gateway.ouryahoo.com/v1/gslides/mcp
claude mcp add --transport http Google-Drive https://mcp-gateway.ouryahoo.com/v1/gdrive/mcp
claude mcp login Google-Slides
claude mcp login Google-Drive
claude mcp list
```

`login` triggers a Yahoo SSO browser popup; `list` should then show both **Connected**.

**Two gotchas that waste time:**
- **Fully restart Claude Code** (`exit`, then `claude` in a new tab) — MCP servers only load at session startup, so a resumed session won't pick up the change.
- If a server was ever **Disabled** via the `/mcp` menu while troubleshooting, re-enable it — succeeding at auth doesn't undo a disable.

*(Discovered by the team during the June test run. If Claude's own setup instructions ever point you at the public `*.googleapis.com` MCP URLs, that's the trap — always use the `mcp-gateway.ouryahoo.com` gateway.)*

## How it's built (for maintainers)

- `SKILL.md` — the main flow: gather → draft → review → post.
- `config.json` — the shared deck pointer + team roster (names, emails, roles, timezones).
- `references/template-rules.md` — how it picks a template and fills it (by hidden tags on each slide), the week layout, image masking, and styling rules.
- `references/slides-recipes.md` — the exact Google Slides API calls.
- `references/gathering.md` — how it pulls your week from each source.
- `references/brand.md` — the brand palette, type, and layouts.

The shared deck holds a **library of template slides** (behind a "Templates — do not present" divider). The skill copies and fills those — so to change how updates look, edit the templates in the deck, not the skill.
