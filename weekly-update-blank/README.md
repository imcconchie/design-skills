# Weekly Update (blank)

The team-agnostic starter edition of the weekly-update skill: **complete machinery, no team baked in.** Adopt it, run the one-time setup, and your team gets the same system Newsgroup Design runs — everyone's weekly update auto-gathered from their tools and rolled into one shared, on-brand Google Slides deck the lead presents to leadership.

## Adopting it (team lead — one time)

Whoever runs setup becomes the lead: the deck's curator and presenter.

1. **Get the skill.** Clone the repo (or `git pull`), then symlink:
   ```bash
   ln -s "$(pwd)/weekly-update-blank" ~/.claude/skills/weekly-update-blank
   ```
2. **Connect your tools** in Claude: Google Slides + Google Drive (point them at the internal gateway — see Troubleshooting below), plus Linear/Jira, Figma, and Glean as available.
3. **Run it** — say "set up weekly updates for my team." Setup asks for your team's **Slack channel** first: if a roster (from the **roster-builder** skill, blank or team-named) exists it reads team title, members, and squads from it; if not, it runs roster-builder for you. Then it asks **roles** (who's gated vs. auto-post), confirms the derived names (deck title, leads-section name, squad order), creates the deck **from the org starter deck** (brand + slide templates included), and writes everything into `config.json`.
4. **Commit `config.json`.** That's what makes every teammate's run land in the same deck.

## Using it (every teammate, after setup)

Say **`/weekly-update-blank`** — or just "put together my weekly update." It gathers your week, shows you a draft, and posts it to the shared deck (designers post after a glance; managers approve before anything posts). Your first run asks your timezone once so your Friday auto-run fires at noon *your* time, and offers to schedule it.

## Good to know

- **The starter deck matters.** The skill can't build slides without its template library; the deck is created by copying `config.starter_deck_id`, which carries both the Yahoo brand and those templates. Don't create the deck by hand from the raw brand template.
- **Hand your links to Claude, don't paste them into the deck.** Give it the URL and it sets the right label (`View in Figma`, `View in Linear`, `Prototype`, `Readout`) and keeps it black and underlined. A link pasted straight into Google Slides comes out **blue** with whatever wording you typed. If that happens, just re-run and it repairs the colour.
- **Images:** a Figma link that points at a specific frame auto-renders onto the slide; a bare file link makes the skill ask which frame. A Drive image or public image URL always places. Anything unresolved keeps a placeholder — never a stand-in.
- **Re-running is safe.** Hand-edits in the deck are detected and never silently overwritten; you can lock your slide before PTO.
- **Blank vs. configured:** this copy stays blank in the repo. Your configured instance is your team's own — if you fix a bug in one, port it to the other.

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

- `SKILL.md` — Phase 0 (one-time team setup) + the main flow: gather → draft → review → post.
- `config.json` — ships blank; setup fills it (deck pointer, roster source, members, roles, squads, leads section, deck_map cache).
- `references/template-rules.md` — slide template slot map, link-label + styling rules, images, week assembly.
- `references/slides-recipes.md` — the exact Google Slides API calls (three-tier cheap reads, scaffold, concurrency).
- `references/gathering.md` — how it pulls a week from each source.
- `references/brand.md` — the brand palette, type, and layouts.

The deck's slide templates live in the **org starter deck** (behind a "Templates — do not present" divider), not in the skill — to change how slides look, publish an updated starter and swap `starter_deck_id`.
