---
name: weekly-update
description: Generate a teammate's weekly status update and append it to one shared Google Slides deck — the kind a team lead takes to leadership each week. Auto-gathers the week's work from past Claude sessions, Linear, and Figma, drafts a single clean slide (name, projects, what progressed, 1–2 visuals), shows it to the person to confirm and add anything that wasn't captured, then writes it into the shared deck. Built so a whole team can each run it and the deck assembles itself. Trigger whenever someone wants to write, post, or compile a weekly/EOW/Friday update, a status update, a "what I worked on this week" summary, or wants their work added to the team update deck — including phrasings like "weekly update", "my update for the week", "my weekly status", "EOW update", "Friday update", "add me to the deck", "what did I get done this week", "wrap up my week", or "team weekly summary". Also trigger when someone wants to schedule or automate these updates — "turn on my weekly auto-update", "schedule my Friday update", "auto-post my update every week" — or to run one early ("run my update now before I'm on PTO", "do my update early and lock it"). Especially useful for design teams who want updates to roll up to an exec automatically with light per-person oversight rather than one person hand-collecting everyone's status.
---

# Weekly Update

A teammate is wrapping up their week. Your job is to do the gathering and drafting *for* them, then let them glance, fix, and approve — and write the result into one shared deck a lead takes to leadership.

The whole point is **automation with light oversight**: the person should spend a minute reviewing, not an hour writing. Don't ask them to tell you what they did — go find it, show them, and let them correct you.

The skill runs in four phases:

1. **Gather** — pull the week's work from the person's tools (past Claude sessions, Linear, Figma). Auto-discover as much as you can.
2. **Draft** — turn it into one slide's worth of content: name, project(s), what moved, 1–2 visuals.
3. **Confirm** — show the draft, ask once for additions/fixes. This is the oversight step. Some work (Claude.ai chats, pure-Figma days) won't show up in the gather — the person backfills it here.
4. **Post** — upsert their slide into the shared Google Slides deck.

## Voice

Plain and warm, not corporate. This is an internal update, not a press release. Bullets should read like a person talking: "Shipped the notifications empty-state designs" — not "Executed deliverables pertaining to notification states." No filler, no hype, no "I'm pleased to report." If a week was quiet, a short honest slide is better than padding.

## Finding the tools you need

This skill leans on MCP tools whose exact IDs differ from person to person (Google Slides, Google Drive). **Don't assume tool IDs.** When you need one, use `ToolSearch` to find it by keyword:

- Google Slides → search `"slides presentations"` (you'll want `create`, `get`, `batchupdate`)
- Google Drive → search `"drive files"` and `"drive permissions"` (for uploading and sharing images)
- Past sessions → `mcp__ccd_session_mgmt__list_sessions`, `mcp__ccd_session_mgmt__search_session_transcripts` (stable IDs)
- Linear → `mcp__linear-server__*` (stable IDs)
- Figma → `mcp__plugin_figma_figma__*` and `mcp__figma-console__*` (stable IDs)
- Screenshots of a running prototype → the `preview_*` tools

If a category's tools aren't connected, **don't skip it silently** — name it in the preflight check (see Phase 1) so the person can connect it or tell you to proceed without it. A missing source isn't an *error*, but it shouldn't be *invisible* either: a thin gather is usually a disconnected tool, not a quiet week.

## Phase 1: Gather

**Preflight — check connections out loud.** Before gathering, look at which sources are actually connected and say so in one honest line, e.g. *"I can see Sessions + Linear. Figma and Slides aren't connected — want to connect them first, or should I lean on your input for those?"* The gather is only as good as what's connected, so surface the gap rather than working around it quietly, and wait for the person's call before proceeding. On a **scheduled/unattended run** there's no one to answer in the moment — so this same check runs *earlier* as a connection sweep (see [Scheduling](#scheduling-and-running-early)).

Figure out the week's date range first. The **current week** runs Monday through today (or through Friday if today is the weekend). Compute it from the system date and remember it as the *week key* (the Monday's date, e.g. `2026-06-01`) — you'll need it to label and de-duplicate the slide.

Then pull from each available source in parallel:

**Past Claude sessions** — `list_sessions`, then `search_session_transcripts` for sessions in the date range. These capture Claude Code / Cowork work well. Read session titles and summaries to recover what projects were touched and what got done. You don't need to read full transcripts — titles and summaries are usually enough.

**Linear** — find the person (`get_user` for "me"), then `list_issues` assigned to them, updated within the week. Note what moved: issues completed, moved to in-progress, or newly created. Group by project.

**Figma** — Figma has no clean "files I touched this week" query, so do what's available: `figma_list_open_files` / `figma_list_slides` to see what's currently open, and capture file/frame URLs for anything clearly part of this week's work. Don't over-reach here; the Confirm step catches what you miss.

**Don't pull the calendar or email.** Meetings aren't the story — what got designed and shipped is.

See [references/gathering.md](references/gathering.md) for the specific queries and filters.

## Phase 2: Draft the slide — visuals first

**Show, don't tell.** A weekly update leads with images; text is the fallback. So shape the week into a few **highlights**, and for each one find the strongest **visual** — that's what drives which template gets used in Phase 4.

For each highlight capture:
- **Title** — a short bold line ("Weekly-update skill").
- **Description** — one plain sentence of what it is / what moved.
- **Visual** — a Figma frame, prototype screenshot, or other image (see image sources in [references/template-rules.md](references/template-rules.md)), and whether it links to / embeds a **prototype**.
- **Prototype link** — if there's a clickable prototype.

Also capture, for the header on every slide:
- **Team** — the person's squad (from the Newsgroup Design Onboarding doc; Jasmine & Iain → Newsgroup Design).
- **Name** — First Last.

Try hard to source a visual before settling for a text-only week. Write the draft as a small structured block (team, name, week, highlights[{title, description, visual, proto-link}]) — Phase 4 uses the visual count + prototype flags to pick the template.

## Phase 3: Review — and how much of a gate it is depends on the person's role

The deck is a **work-in-progress draft**, not the leadership presentation. The lead curates it before reading it out to leadership, so there's always a human between the WIP deck and execs actually seeing it. That curation step is what lets designers post freely while managers stay gated.

**First check `config.gate_all`.** If it's `true`, *everyone* is gated regardless of role: follow the **Manager** path below for every person — always show a full preview and post nothing until they explicitly approve, and on scheduled/unattended runs hold the draft and ping for review rather than auto-posting. This is a temporary team-wide setting (it's there while the skill is being hardened); when it's `false` or absent, use the per-person role logic below.

Look up the person in `config.json` (match by name/email) to get their **role**. Two modes:

**Designer → light review, posting is automatic.**
The point is to save them effort and to fill their slot even when they're not around. So:
- If they're **running it interactively:** show the draft, ask once "anything to add, cut, or fix?", apply edits, then post. Make clear *why* you ask — Claude.ai chats or a heads-down Figma day may not have surfaced in the gather.
- If it's an **unattended/scheduled run** (e.g. Friday morning and they're out): post the draft as-is. A reasonable auto-generated slide in the WIP deck beats an empty slot, and the lead's curation pass is the backstop.

**Manager → hard gate, nothing posts without approval.**
Managers' work skews sensitive and higher-altitude (decisions, unblocking, steering), so:
- Always show a full preview and let them edit *via the skill*. Nothing is written to the deck until they explicitly approve.
- If it's unattended/scheduled and they're absent, **do not post** — hold the draft. An empty slot is the correct, safe outcome for sensitive work.
- When unsure whether something is shareable, leave it *out* of the draft and flag it, rather than posting and hoping they catch it.

In both modes, confirm visuals before attaching — make sure a screenshot or Figma link is the right one and safe to show.

## Phase 4: Post to the shared deck

All updates go into **one shared Google Slides deck** so the lead opens a single, always-current file. The deck pointer lives in [config.json](config.json) — this is what makes the whole team roll up to the same place.

The deck must look like it came from Central Design, since a lead presents it. The reliable way to get that is to **copy the official Yahoo brand template** (`config.brand_template_id`) so the deck inherits InterTight, the brand palette, and the template's layouts — rather than styling a blank deck by hand. See [references/brand.md](references/brand.md) for the palette/typography and layout vocabulary, and [references/slides-recipes.md](references/slides-recipes.md) for the exact API calls. The flow:

1. **Read `config.json`.** If it has a `deck_id`, use it.
2. **If `deck_id` is empty (first run ever):** copy the brand template (`drive.copy` from `config.brand_template_id`), strip its example slides down to a clean cover, retitle it, write the new `deck_id` and `deck_url` back into `config.json`, and tell the person to commit `config.json` so teammates share the same deck. Share the deck with the lead and team (see recipes).
3. **Pick the template and fill it — don't build slides from scratch.** The deck holds a library of designer-made template slides. Based on the draft (how many visuals, whether any link to a prototype, or one big moment, or no visual), select the right template **by kind** and fill it. The full ruleset — selection table, week assembly (reverse-chronological, `divider` opens each week and `closer` ends it), the team+name header, image masking, and image sources — is in **[references/template-rules.md](references/template-rules.md)**. The mechanics (duplicate → find slots by alt-text tag → `replaceImage` → set text) are in [references/slides-recipes.md](references/slides-recipes.md).
4. **Place it in the right week block, never clobbering hand-edits.** Weeks run newest-first. Each person gets one content slide per week; the skill stamps every slide it writes (fingerprint in speaker notes). On a re-run: unchanged → refresh; hand-edited → don't overwrite, ask first (and on an unattended run, leave it). A `locked` slide is skipped entirely.
5. **Visuals need a reachable URL.** A `preview_screenshot` or Figma export must be uploaded to Drive (link-readable) before `replaceImage` can place it. Rounded corners are preserved by the template's pre-masked placeholders (see template-rules.md).

When done, give the person the **deck URL** and a one-line confirmation of what was posted (e.g. "Added your slide to this week's section").

## Scheduling and running early

The skill is meant to run **automatically every Friday at 12:00 in the person's local time**, so their slide is there whether or not they remember (or are around). This is a per-person schedule — each teammate sets up their own, in their own timezone, because the run needs *their* sessions, Linear, and Figma.

**Setting up the weekly schedule.** When someone asks to turn on the auto-run (or runs the skill for the first time), offer to create the recurring task using the environment's scheduling tools: fire `weekly-update` every Friday at noon, in their timezone (from `config.json` member entry, or ask once). The scheduled run is **unattended**, so it follows the unattended paths in Phase 3 — designers post the draft; managers hold it.

**Connection sweep (the unattended version of the preflight check).** *[Planned — pairs with the scheduled run.]* Because nobody's present to answer a connection prompt on a scheduled run, the same check runs **~30 minutes before** the real run as a separate sweep: it wakes/verifies the person's MCP sources (Sessions, Linear, Figma, Slides) and, if something's still down, pings them so there's a window to connect it before the update fires. While `gate_all` is on this is belt-and-suspenders — a failed sweep just yields a thinner draft that's *held* for review, never auto-posted — but it's what keeps unattended runs from quietly missing a whole tool's worth of work once auto-posting is back on.

**Running early (the PTO case).** Anyone can run the skill any day — heading out Thursday, run it Wednesday and edit your slide while you're here. Nothing special is needed; it drafts and posts (or, for managers, gates) exactly as normal.

The one thing to handle: when someone finalizes early, **offer to lock the slide** so the Friday auto-run skips them. Locking writes a `locked` flag into the slide's stamp (see recipes). On any scheduled/unattended run:
- **Slide is locked** → skip this person entirely; their slide is final.
- **Slide was hand-edited but not locked** → leave it as-is, don't overwrite (same protection as Phase 4).
- **Otherwise** → refresh with the latest week's work.

So "run in advance" + "lock" gives a clean PTO flow: run Wednesday, edit, lock, leave — Friday's run won't touch it. If they'd rather it keep updating with any late-week work, they just don't lock it, and the edit-protection still keeps their changes safe.

Managers can schedule too, but a scheduled manager run only **drafts and pings them to review** — it never posts unattended.

## Notes on rollout

- **Single-user first.** For a v1, one person runs it end-to-end and the deck is created on their first run. Once it looks right, commit `config.json` with the real `deck_id` and teammates symlink the skill and run it themselves — every run lands in the same deck.
- **Keep it team-agnostic.** Deck title, lead's email, members, and roles all live in `config.json`, never hardcoded here, so any team can adopt this.
- **Covering absences** is handled by the weekly schedule — see the **Scheduling and running early** section above.
