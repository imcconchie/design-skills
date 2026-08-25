---
name: weekly-update
description: Generate a teammate's weekly status update and append it to one shared Google Slides deck — the kind a team lead takes to leadership each week. Auto-gathers the week's work from across the person's tools — past Claude sessions, Linear and Jira, Slack, calendar, and Google Drive docs — drafts a clean slide for each project that rose to the top that week (a weekly update can span several), shows it to the person to confirm and add anything that wasn't captured, then writes it into the shared deck. Built so a whole team can each run it and the deck assembles itself. Trigger whenever someone wants to write, post, or compile a weekly/EOW/Friday update, a status update, a "what I worked on this week" summary, or wants their work added to the team update deck — including phrasings like "weekly update", "my update for the week", "my weekly status", "EOW update", "Friday update", "add me to the deck", "what did I get done this week", "wrap up my week", or "team weekly summary". Also trigger when someone wants to schedule or automate these updates — "turn on my weekly auto-update", "schedule my Friday update", "auto-post my update every week" — or to run one early ("run my update now before I'm on PTO", "do my update early and lock it"). Also handles how much control the person wants over a given run — "I'll write it myself", "just draft it and let me review", "run the whole thing and post it" — which map to the manual / review / auto modes in Phase 3. Especially useful for design teams who want updates to roll up to an exec automatically with light per-person oversight rather than one person hand-collecting everyone's status.
---

# Weekly Update

A teammate is wrapping up their week. Your job is to do the gathering and drafting *for* them, then let them glance, fix, and approve — and write the result into one shared deck a lead takes to leadership.

The whole point is **automation with light oversight**: the person should spend a minute reviewing, not an hour writing. Don't ask them to tell you what they did — go find it, show them, and let them correct you.

## Step 0: Ask which mode — before anything else

**On an interactive run where the person hasn't already said how they want it done, ASK FIRST.** Don't silently fall through to a default and announce it. The choice is the point, and it has to happen *before* the gather, because `manual` skips gathering entirely and a gather nobody wanted is wasted time and tokens.

**Use the environment's option picker** (in Claude Code, the `AskUserQuestion` tool) so it renders as a real menu rather than three lines of prose they have to answer in writing. Header: `Run mode`. Put their default first and mark it `(default)` in the label, so picking nothing sensible still lands somewhere sensible.

Describe each mode by **what it saves them and who it suits**, not by who performs which step. "You do this, I do that" tells them the mechanics; it doesn't tell them which one is theirs.

| Option label | Description to show |
|---|---|
| `Auto (default)` | Gathers your week, drafts the slides, and posts them, then tells you what landed. Good if you would rather not think about the weekly update at all. |
| `Review` | Gathers your week and drafts the slides, then shows you everything before anything posts. Good when the week includes sensitive or in-progress work you want to vet first. |
| `Manual` | Claude does not search your files or activity. You walk through your week in your own words, and it builds and organizes the slides from what you give it. Good if your update is already top of mind and you would rather bring it yourself than have it assembled for you. |

Keep this order: **Auto first and marked as the default**, then Review, then Manual. Auto is the default for everyone, because the whole point of the skill is that the slot fills itself. Anyone who wants a gate sets `mode: "review"` in their `config.json` entry, and `gate_all: true` still forces review for the whole team.

Skip the question entirely — and go straight to the resolved mode — when they already named a mode in their request ("just draft it and let me review"), or when it's an **unattended/scheduled run** (nobody's there to answer, so use their configured or default mode).

Full behavior for each mode is in [Phase 3](#phase-3-review--three-modes-from-hands-on-to-hands-off).

The skill runs in four phases:

1. **Gather** — pull the week's work from the person's tools (past Claude sessions, Linear/Jira, Slack, calendar, Drive, Figma). Auto-discover as much as you can.
2. **Draft** — shape the week into **one slide per project**: project name, what moved, a link, an image.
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
- Jira → search `"jira"` (`searchJiraIssuesUsingJql`, `getAccessibleAtlassianResources` for the `cloudId`); Jira is also indexed in Glean (`app:jira`)
- Glean (Slack, Drive, Jira in one search) → search `"glean search"` — date filters plus people facets. Prefer **`from:me`** (the generic facet — created/updated/commented by the person); `owner:me` matches *creator only* and often returns nothing, so don't lead with it. A bare `query: "*"` with `owner:me` will frequently come back empty — use `from:me` instead.
- Figma → `mcp__figma-console__*` (stable IDs). **Version history** = `figma_get_file_versions` — REST, works without the live Desktop Bridge plugin (just needs the file URL + token). Live screenshots (`figma_capture_screenshot`) *do* need the plugin connected.
- Slack → search `"slack"` (`slack_search_*` for the person's own posts, `slack_read_thread`)
- Google Calendar → search `"calendar events"` (`calendar-events-list`) — ownership & anomalies, not meeting lists
- Google Docs / Sheets → search `"docs documents"` and `"sheets"` to read a doc's contents and classify it
- Screenshots of a running prototype → the `preview_*` tools

If a category's tools aren't connected, **don't skip it silently** — name it in the preflight check (see Phase 1) so the person can connect it or tell you to proceed without it. A missing source isn't an *error*, but it shouldn't be *invisible* either: a thin gather is usually a disconnected tool, not a quiet week.

## Phase 1: Gather

**The mode is already settled by now (Step 0).** In `manual` mode, skip this phase — the person is writing their own content, so gathering just spends time and tokens on a draft that gets thrown away. Offer the gather only if they ask for it as reference.

**Preflight — check connections out loud.** Before gathering, look at which sources are actually connected and say so in one honest line, e.g. *"I can see Sessions + Linear. Figma and Slides aren't connected — want to connect them first, or should I lean on your input for those?"* The gather is only as good as what's connected, so surface the gap rather than working around it quietly, and wait for the person's call before proceeding. **If Google Slides/Drive specifically fail with a "does not support dynamic client registration" error, don't treat it as a generic reconnect** — it means the connector is pointed at Google's public endpoints instead of the internal gateway. Point the person to [README → Troubleshooting](README.md#troubleshooting-google-slides--drive-wont-connect) for the exact fix. On a **scheduled/unattended run** there's no one to answer in the moment — so this same check runs *earlier* as a connection sweep (see [Scheduling](#scheduling-and-running-early)).

Figure out the week's date range first. The **current week** runs Monday through today (or through Friday if today is the weekend). Compute it from the system date and remember it as the *week key* (the Monday's date, e.g. `2026-06-01`) — you'll need it to label and de-duplicate the slide.

Then pull from each available source in parallel. Treat every source as a **weak signal, not a verdict** — weight toward what was *produced* over where time was merely *spent*, and let corroboration *across* sources (never any single one) decide what's a real highlight. See gathering.md's **"Signals, not a formula."**

**Past Claude sessions** — `list_sessions`, then `search_session_transcripts` for sessions in the date range. These capture Claude Code / Cowork work well. Read session titles and summaries to recover what projects were touched and what got done. You don't need to read full transcripts — titles and summaries are usually enough.

**Linear** — find the person (`get_user` for "me"), then `list_issues` assigned to them, updated within the week. Note what moved: issues completed, moved to in-progress, or newly created. Group by project.

**Jira** — pull alongside Linear until Linear is fully rolled out. **Role-aware:** for an **IC designer**, surface tickets they *contributed to* (owned via JQL, plus ones they only commented on via Glean `app:jira from:me`); for a **lead**, Jira is mostly tooling/admin noise (access and seat requests) — weight it low or skip. See gathering.md.

**Figma** — pull **version history** for the files this person was in this week (found via their Slack/session/doc links): `figma_get_file_versions` (REST — just the file URL + their token, no live plugin), filtered to the week **and to their own edits** (match the version author's stable `user.id` to their `config.json` `figma_id` — not the display name, which renames/collides — and drop the system "Figma" author), so a shared file isn't credited to everyone or double-counted. Labeled versions like "Components published" are the strongest signal. Auto-attach the file link. For the **image**: if a Figma link points at a specific frame (a `node-id` in the URL), auto-render that frame via the official Figma export and place it (works cloud-side, even unattended); if the link is just a bare file with no frame, **ask which frame — never guess** (leave the placeholder on an unattended run). See gathering.md and template-rules.md.

**Slack** — the person's own posts in the week (public channels, skip DMs): progress they narrate in their own words, and links they dropped to docs/Figma — a posted link both flags what matters and points you at the artifact. Not a time signal — use it for narrative and corroboration.

**Google Drive (Docs / Slides / Sheets)** — docs they created or last-edited this week; read enough of each to classify it (strategy doc, PRD, spec, deck). See gathering.md for what "heavily edited" means in practice, since there's no dwell-time signal in the API.

**Calendar — ownership & anomalies, not attendance; never email.** Don't list meetings, and don't treat a full calendar as impact — attendance is the weakest signal there is. Pull two things: meetings the person *owned/organized* (especially one-offs), and anomalies they *created* — a workshop, working session, or project focus block. Drop the standing cadence. It's a weak hint of where attention went, never proof anything moved. Email stays off-limits.

See [references/gathering.md](references/gathering.md) for the specific queries and filters.

## Phase 2: Draft — one slide per project, links first

Each project the person worked on becomes **its own slide**. So shape the week into **projects** (strongest first — weight by impact: what was *produced* and where signals *converge* across sources, not raw time or meeting count), and for each one capture a small block:

- **Project** — the project name, inferred from the gather.
- **Body** — a plain-language paragraph of what moved on it this week.
- **Prototype / other link** — resolve this *first*. While gathering, watch for obvious project links (a Figma prototype, a Vercel/deploy URL, a PR) and **auto-attach** them; a link is also the route to an image, so it comes before the image.
- **Image** — a *real* visual, ideally **derived from the link** (Figma frame export, prototype screenshot). **Never fabricate one.** If none can be sourced, that becomes a prompt at the confirm step — the slide keeps its placeholder rather than a stand-in.

**Split, don't bundle.** Distinct workstreams are distinct slides — don't collapse them into one "general" umbrella slide just because the week was light or they share a loose theme. If the gather surfaces a shipped fix, a tool you set up, and a doc you wrote, that's **three slides**, not one. When you're unsure whether two threads are one project or two, **default to splitting** — a short honest slide reads better than a padded bundle, and Confirm is where the person merges any you over-split. (Most weeks land at one to three slides.)

**Hard cap: three slides per person.** A whole team rolls up into one deck, so three designers at five slides each is fifteen slides the lead has to wade through. Never post more than **three** project slides for one person in a week. When the gather yields **more than three** projects, *you* pick the top three — rank by the same impact weighting used throughout (what was **produced**, and where signals **converge across sources** — not raw time or meeting count), and keep the strongest three. Don't bundle the extras into a slide to sneak them in, and don't silently drop them: at the **Confirm** step, name what didn't make the cut ("I also saw X and Y but kept the top three — want to swap one in?") so the person can trade one out. On an unattended run, post the top three and leave the rest unmentioned. The cap is three even after any merges from the split-don't-bundle rule.

Also, for the header on every slide:
- **Squad** — from the person's `config.json` entry (team stays "Newsgroup Design").
- **Name** — First Last.
- **Week** — the **Friday** date, formatted `MMM D, YYYY`.

Write the draft as one block per project: `{project, body, link, image, squad, name, week}`. The full slot map, the links-first logic, the never-fabricate-image rule, and prototype-link styling all live in [references/template-rules.md](references/template-rules.md).

## Phase 3: Review — three modes, from hands-on to hands-off

The deck is a **work-in-progress draft**, not the leadership presentation. The lead curates it before reading it out to leadership, so there's always a human between the WIP deck and execs actually seeing it. That curation step is what makes the hands-off modes safe.

**Pick the mode first**, in this order of precedence:

1. **What the person said this run** — "do it manually", "just draft it and let me review", "run the whole thing", "post it for me" → use that, no matter what config says. This is the fastest way to try a different mode without editing anything.
   **If they haven't said and someone's there to ask, ask** (see [Step 0](#step-0-ask-which-mode--before-anything-else)) — the fall-throughs below are for unattended runs and for when the person declines to pick.
2. **Their `mode` in `config.json`** (`manual` | `review` | `auto`), if set.
3. **The default: `auto`.** Same for everyone — the skill exists so the slot fills itself. Managers and leads who want a gate set `mode: "review"` on their config entry rather than relying on their role.

`config.gate_all: true` overrides everything and forces `review` for everyone (team-wide kill switch).

Say which mode you're in, in one short line, before doing the work — *"Running in review mode: I'll draft it and show you before anything posts."* The person should never have to guess whether something is about to be written to the deck.

---

### `manual` — you bring the week, it builds the slides

For when the person would rather write their own update than have one assembled from their activity. **Don't gather, and don't draft words for them.** What the skill contributes here is the deck work, not the writing.

**Open with a real prompt, not a bare "what did you do?"** Tell them the shape of what you need, so they can dump it in one go instead of being interviewed field by field:

> **Tell me about your week — up to three projects.** For each one:
> - **What it's called** (however you'd say it out loud)
> - **What actually moved** — a couple of sentences. What shipped, landed, got decided or unblocked, rather than what you attended.
> - **A link**, if there is one (Figma, Linear, GitHub, a doc, a prototype). Paste it here and I'll label and style it correctly.
> - **An image**, if you have one — a Drive image, a public image URL, or a Figma link pointing at a specific frame.
>
> Write it however you like: all three at once, one at a time, bullets, or a paste from somewhere else.

Then:

- **Take it in whatever form it arrives** — prose, bullets, a paste, dictation. Don't make them re-format.
- **Three projects max**, same as every other mode. If they give you more, say so and ask which three matter most; don't silently drop any.
- **Their words go in as their words.** Tidy obvious typos, but don't rewrite their voice into the skill's. Don't pad a short entry to make it look fuller — a two-line honest update is fine.
- **Ask once for anything missing** (no link, no image), then let it be empty. Never invent a link or fabricate an image.
- **Show the assembled slides before posting.** They wrote the words, so this isn't an approval gate on the content — it's a check on *placement*: which week and squad section, how the link label came out, whether the image landed. Say what you're about to write, post on their go-ahead, then give them the deck URL.
- **The skill still does all of this for them:** picks and fills the template, preserves type styling, sets the category link label (words only, no arrow — the button art has one) in black, underlined, 11 pt, places and sizes the image, drops each slide into the right week and squad section, and stamps it.
- If they'd like a starting point, offer the gather as *reference only* — never as a draft that becomes the slide unless they ask for that.
- **Unattended runs can't use this mode** (there's nobody to write it). Skip the person and leave the slot empty.

### `review` — the skill drafts, you approve

The safe middle, and what to set when your work needs vetting before it posts. Nothing reaches the deck without an explicit yes.

- Gather and draft as normal, then show the **full** preview: every project slide's title, body, link, and image.
- Let them edit *through the skill* — swap a project, cut one, rewrite a line, change a link — and re-show until they approve.
- Say plainly what will happen on approval: how many slides, into which week and squad section.
- **Nothing is written until they approve.** On an unattended/scheduled run, hold the draft and ping them rather than posting.
- When unsure whether something is shareable, leave it *out* and flag it, rather than posting and hoping they catch it.

### `auto` — the skill drafts and posts

The default. The point is to save them the effort and to fill their slot even when they're not around.

- Gather, draft, post — then **tell them what landed** and give them the deck URL, so it's reviewable after the fact rather than unreviewable.
- If they're **there interactively**, still ask once — *"anything to add, cut, or fix?"* — apply edits, then post. Make clear *why*: Claude.ai chats or a heads-down Figma day may not have surfaced in the gather. Asking once is not the same as gating; if they don't answer, it posts.
- If it's **unattended/scheduled**, post the draft as-is. A reasonable auto-generated slide in the WIP deck beats an empty slot, and the lead's curation pass is the backstop.
- Because nothing is gated here, be conservative about what goes in: if something looks sensitive or you can't verify a link, leave it out and note it rather than posting it.

---

In every mode, **confirm the prototype link and any image before attaching** — make sure each is the right one and safe to show. And in every mode the same rules apply downstream: max three slides per person, one slide per project, never a fabricated image.

## Phase 4: Post to the shared deck

All updates go into **one shared Google Slides deck** so the lead opens a single, always-current file. The deck pointer lives in [config.json](config.json) — this is what makes the whole team roll up to the same place.

The deck must look like it came from Central Design, since a lead presents it. The reliable way to get that is to **copy the official Yahoo brand template** (`config.brand_template_id`) so the deck inherits InterTight, the brand palette, and the template's layouts — rather than styling a blank deck by hand. See [references/brand.md](references/brand.md) for the palette/typography and layout vocabulary, and [references/slides-recipes.md](references/slides-recipes.md) for the exact API calls. The flow:

1. **Read `config.json`.** If it has a `deck_id`, use it.
2. **If `deck_id` is empty (first run ever):** copy the brand template (`drive.copy` from `config.brand_template_id`), strip its example slides down to a clean cover, retitle it, write the new `deck_id` and `deck_url` back into `config.json`, and tell the person to commit `config.json` so teammates share the same deck. Share the deck with the lead and team (see recipes). While you're here (you've read the whole deck to strip it), also record the `deck_map` — see the next point.
3. **Read the deck *cheaply* — never pull the whole presentation on a normal run.** The deck only grows (every week stays in it forever), so don't re-read the archive to add one slide. Resolve the static parts (template slides, their slots, layouts) from `config.deck_map` — a one-time cache; build it the first time it's empty and commit it. Then read a **tiny index** (`slides.get` masked to object IDs only) to see what already exists and where to insert, since every slide has a deterministic id. Read a **single page** (`slides.pages.get`) only for a slide you're refreshing, to check its hand-edit stamp. The full read is a rare, self-healing fallback (empty/stale map). The whole three-tier recipe is in **[references/slides-recipes.md](references/slides-recipes.md) §2**.
4. **Fill one `kind=project` slide per project — don't build slides from scratch.** There's a single content template, tagged `wu:template kind=project`; duplicate it once per project and fill its tagged slots — `wu:squad`, `wu:week`, `wu:project`, `wu:body`, `wu:name`, `wu:image:1`, `wu:proto-link` — using the in-place text method so styling carries over. The full ruleset (slot map, **links-first**, **never-fabricate-images**, **prototype-link kept black**, the **gray-block-delete-on-image** mechanic, and image-source priority) is in **[references/template-rules.md](references/template-rules.md)**; the exact API calls are in **[references/slides-recipes.md](references/slides-recipes.md)**.
5. **Make sure the week's frame exists, then drop your slides into your squad's section — never clobbering hand-edits.** The week frame (week divider → a squad divider per squad, Newsgroup Leads last → closer) is a **scaffold** built once per week, not per person: if `divider_<week_key>` is missing, open the week (see recipes §3); if it's there, go straight to filling. A per-person run then only places its own project slides right after `squaddiv_<week_key>_<its-squad>` and **never creates or moves a divider** — that separation is what keeps the Friday rush from scrambling the deck. Each slide gets a deterministic id (`wk_<week_key>_<firstname>_<project-slug>`); the skill stamps every slide (fingerprint in speaker notes). On a re-run: unchanged → refresh; hand-edited → don't overwrite (ask on an interactive run, leave it on an unattended one); a `locked` slide is skipped entirely. Concurrency + scaffold details in [references/slides-recipes.md](references/slides-recipes.md) §3–§4 and [Scheduling](#scheduling-and-running-early).
6. **A real image needs a reachable source, and we never stand one in.** Place an image only if it resolves to a direct URL or a Drive file (a `preview_screenshot` or Figma export is uploaded to Drive first). Drop it into the gray block's bounds with `createImage`, then delete the gray block. If no image resolves, **leave the placeholder and prompt** — don't fabricate.

When done, give the person the **deck URL** and a one-line confirmation of what was posted (e.g. "Added 3 project slides to this week's section").

## Scheduling and running early

The skill is meant to run **automatically every Friday at 12:00 in the person's local time**, so their slide is there whether or not they remember (or are around). This is a per-person schedule — each teammate sets up their own, in their own timezone, because the run needs *their* sessions, Linear, and Figma.

**Setting up the weekly schedule.** When someone asks to turn on the auto-run (or runs the skill for the first time), offer to create the recurring task using the environment's scheduling tools: fire `weekly-update` every Friday at noon, in their timezone (from `config.json` member entry, or ask once). The scheduled run is **unattended**, so it follows the unattended paths in Phase 3 by mode: `auto` posts the draft, `review` holds it and pings for review, and `manual` is skipped entirely (nobody's there to write it).

**Open the week before the rush — pre-generate the scaffold.** When lots of people run at noon at once, the deck gets scrambled by *everyone trying to build the same week frame simultaneously* — duplicate week dividers, half-formed squad sections, slides in the wrong place. Avoid it by **creating the whole week frame once, up front**: the week divider, one squad divider per squad in `config.squad_order` that has members (Newsgroup Leads last), and the closer. Two things make this reliable:
- **A scaffold pass runs at 10:00 PT Friday** — two hours ahead of the noon runs. It's a single scheduled task (owned by the lead, or any one designated account — *not* per-person) that only opens the week's frame and posts no one's content. Offer to set this up alongside the first person's schedule. It's idempotent: if the frame already exists it does nothing.
- **Lazy fallback for early/manual runs.** If someone runs before the scaffold pass (or it's not set up), the first run of the week creates the frame itself, guarded by the deterministic `divider_<week_key>` id — if that divider already exists, the run skips straight to adding its own slides. So the frame gets built exactly once no matter who arrives first.

With the frame pre-built, each per-person run only drops its own project slides into its squad's existing section and never touches a divider — which is what keeps concurrent runs out of each other's way. The mechanics (idempotency, positioning relative to your own squad divider, re-reading the index right before positioning) are in [references/slides-recipes.md](references/slides-recipes.md) §3–§4.

**Connection sweep (the unattended version of the preflight check).** *[Planned — pairs with the scheduled run.]* Because nobody's present to answer a connection prompt on a scheduled run, the same check runs **~30 minutes before** the real run as a separate sweep: it wakes/verifies the person's MCP sources (Sessions, Linear, Figma, Slides) and, if something's still down, pings them so there's a window to connect it before the update fires. While `gate_all` is on this is belt-and-suspenders — a failed sweep just yields a thinner draft that's *held* for review, never auto-posted — but it's what keeps unattended runs from quietly missing a whole tool's worth of work once auto-posting is back on.

**Running early (the PTO case).** Anyone can run the skill any day — heading out Thursday, run it Wednesday and edit your slide while you're here. Nothing special is needed; it drafts and posts (or, for managers, gates) exactly as normal.

The one thing to handle: when someone finalizes early, **offer to lock the slide** so the Friday auto-run skips them. Locking writes a `locked` flag into the slide's stamp (see recipes). On any scheduled/unattended run:
- **Slide is locked** → skip this person entirely; their slide is final.
- **Slide was hand-edited but not locked** → leave it as-is, don't overwrite (same protection as Phase 4).
- **Otherwise** → refresh with the latest week's work.

So "run in advance" + "lock" gives a clean PTO flow: run Wednesday, edit, lock, leave — Friday's run won't touch it. If they'd rather it keep updating with any late-week work, they just don't lock it, and the edit-protection still keeps their changes safe.

Managers can schedule too, but a scheduled run in `review` mode only **drafts and pings them to review** — it never posts unattended.

## Notes on rollout

- **Single-user first.** For a v1, one person runs it end-to-end and the deck is created on their first run. Once it looks right, commit `config.json` with the real `deck_id` and teammates symlink the skill and run it themselves — every run lands in the same deck.
- **Keep it team-agnostic.** Deck title, lead's email, members, and roles all live in `config.json`, never hardcoded here, so any team can adopt this.
- **Covering absences** is handled by the weekly schedule — see the **Scheduling and running early** section above.
