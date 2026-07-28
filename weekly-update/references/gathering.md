# Gathering the week's work

Goal: recover what the person did this week with as little input from them as possible. Pull every available source in parallel, then hand a merged picture to the drafting step. Treat every source as best-effort — a missing or empty source is normal, not a failure.

## Signals, not a formula

Every source below is a **weak data point**, not a verdict. None of them — not hours on the calendar, not a stack of Slack messages, not a meeting count — proves where the week's *impact* was. The job is to **triangulate**: when several independent sources point at the same project, that's a real highlight; a signal that shows up alone is a lead to chase at Confirm, not a headline.

Two things this means in practice:

- **Weight toward impact, not time.** "Where did time go" and "where did something move" are different questions. A packed calendar or a long focus block tells you attention was *spent* — it doesn't tell you anything was *produced*. Lean on what the person made (a shipped PR, an authored doc, a decision they narrated) over where they merely were (meetings attended, hours blocked).
- **Don't mechanically total anything.** There's no formula that turns counts into a slide. Use the signals to form a judgment, then let the Confirm step correct it.

## Date range

Compute the current week from the system date:
- **Week key** = the Monday of the current week, formatted `YYYY-MM-DD` (e.g. `2026-06-01`). Use this to label the week section and to build the per-person slide ID.
- **Range** = that Monday through today, or through Friday if today is Saturday/Sunday.

## Past Claude sessions

These capture Claude Code / Cowork work — often the richest source.

1. `mcp__ccd_session_mgmt__list_sessions` — list recent sessions, filter to ones updated within the range.
2. For sessions in range, read the title/summary. Use `mcp__ccd_session_mgmt__search_session_transcripts` if you need to confirm what a session was about or find sessions by topic — but note it can require approval and **may be unavailable on unattended/unsupervised runs**, so treat it as a nice-to-have, not a dependency. Titles + summaries should carry the gather on their own.
3. You usually do **not** need full transcripts. Titles + summaries tell you which projects were touched and the broad strokes of what got done. Pulling full transcripts is slow and rarely changes the slide.

Roll these up into "projects touched" + "things that got done."

## Linear

Solid, fully auto-pullable source for issue-level progress.

1. `mcp__linear-server__get_user` with the "me" identifier to get the current person.
2. `mcp__linear-server__list_issues` filtered to assignee = me, updated within the range.
3. Note state changes that read as progress: moved to Done, moved to In Progress, newly created, or meaningful comments. Group issues by their Linear project.
4. If helpful, `mcp__linear-server__get_project` for the human project name.

Map Linear projects to the same project buckets you got from sessions so the slide isn't fragmented.

## Jira

Until Linear is fully rolled out across the company, Jira is the live tracker for many people — pull it alongside Linear and map issues into the same project buckets. **How much it matters depends on the person's role** (look it up in `config.json`, the same source Phase 3 uses):

- **IC designer → valuable.** You want issues they **contributed to**, not just ones assigned to them — a designer's real involvement often lives in comments and reviews on eng tickets, not tickets they own.
  - Native JQL (`searchJiraIssuesUsingJql`, with the `cloudId` from `getAccessibleAtlassianResources`) covers ownership: `(assignee = currentUser() OR reporter = currentUser()) AND updated >= <monday> AND updated <= <today>`.
  - Native JQL **can't** easily find "tickets I only commented on." For that, query **Glean** with `app:jira` + `from:me` — Glean's `from` means updated/commented/created by the person, so it catches the contribution JQL misses. Use the two together.
- **Lead / manager → mostly noise; weight low or skip.** A lead's Jira footprint is usually tooling and admin — access requests, seat requests, IT support tickets — not design work. Don't surface a "Loom seat request" or an "API key request" as the week's work. If nothing substantive shows up, that's the correct result: lean on docs, sessions, and the meetings they *owned* instead.

## Figma — version history, per file, attributed to the runner

Figma has no global "files I edited this week" endpoint, but it *does* expose per-file **version history** over REST — `figma_get_file_versions` needs only the file URL plus the connected person's token, and the live Desktop Bridge plugin is **not** required (verified). That turns Figma from a blind spot into a real time-stamped, attributed signal. The flow:

1. **Which files? — let triangulation pick them, don't scan.** Collect the Figma file links that showed up in *this person's* Slack posts, sessions, and docs this week. That candidate list bounds the work to files they actually touched. (A small known-files list in `config.json` is fine to add, but links are the primary source — there's no "all my files" endpoint and you shouldn't trawl the org.)
2. **What changed?** For each candidate file, `figma_get_file_versions` with `include_autosaves: true`, filtered to the week's date range. Each entry carries a **timestamp**, an **author**, and — for intentional save points — a **label**.
3. **Was it *them*? — match on the stable Figma user `id`, not the display name.** This step is essential, not optional. Version history lists *every* collaborator, so without it you would (a) credit the person with a teammate's edits and (b) double-count a shared file across everyone's slides. Each version carries `user.id` (a permanent numeric id) **and** `user.handle` (a display name that can be renamed or collide). **Match on `id`** against the member's `figma_id` in `config.json` — the handle is only a human-readable label and a last-resort fallback. Also **drop the system "Figma" author** entirely: those are automated/scheduled snapshots, flagged by the tooling as `attribution_certainty: system_attributed`, not anyone's work. Keep only versions the runner authored. **The roster is the allowlist — only people in `config.members` are ever attributed.** A file edited by anyone *not* on the roster — another designer, a contractor, the system author — contributes nothing to any slide, even on a shared team file. We never create or surface an update for a non-member. **Labeled** versions ("Components published") are the strongest "this shipped" signal — surface those first.
   - **Resolving `figma_id`:** there's no "who am I" lookup in the Figma tools, so resolve each person's id at their **first run** — confirm once ("this is you?") against the id that dominates edits in their own files, then write it to their `config.json` entry. Known ids can be seeded ahead of time. Until a person's id is set, fall back to matching their `name` (works, but unconfirmed — see *Calibrating attribution* below).
4. **Permissions are inherited and read-only.** The call uses the connected person's own Figma token, so it can only ever see files they could already open, and it writes nothing (no sharing or permission changes). Nothing special to configure beyond the token's version-read scope and the author-`id` match — if either is missing, name it in the preflight rather than failing silently.

This is a **corroborating** signal, not a standalone verdict: a file that *changed-by-them-this-week* **and** is *linked in Slack* **and** was *touched in a session* is a confirmed highlight.

### Calibrating attribution (once per person)

The `id` mapping is only *proven* by a run against a known week — the config table alone doesn't confirm it. At onboarding, run the gather for a week whose truth the person already knows and check two things: are *their* edits credited to them, and are non-roster editors (other designers, contractors, the system "Figma" author) correctly left out? A missing or misattributed name means that person's `figma_id` needs setting. This known-week check is what turns "looks right" into "verified."

### The image — auto-render an *explicit* frame, otherwise ask

Version history gives you the **file**, the **milestone**, and the **link**. Whether you can also get the **picture** automatically comes down to one thing: **do you have a specific frame, i.e. a node id?**

- **A frame is explicit → render it, no prompt.** A Figma link that points at a selected frame carries the node id in its URL (`…/design/<fileKey>/File?node-id=1-42` → frame `1:42`). When the gather has such a link (from Slack, a session, or the person's capture spot), export that node to a PNG via the connected Figma MCP and place it — the full recipe is in [slides-recipes.md §5](slides-recipes.md#5-image-and-prototype-link). Prefer the **official Figma MCP export** (works from `fileKey`+`nodeId` against the cloud, so it survives an unattended run); the Desktop Bridge plugin is a bonus, not a requirement.
- **A frame is *not* explicit → ask; never guess.** A bare file link (no `node-id`), or a file with no obvious single frame, means we don't know *which* artboard represents the week's work. **Don't auto-pick one.** On an interactive run, prompt: *"Which frame should I feature? Click it in Figma and paste the link — it'll include the frame — or drop a PNG."* On an **unattended** run there's no one to answer, so **leave the gray placeholder** (same as the never-fabricate rule) and attach the file link.
- **Auto-attach the file/frame link regardless** — we always have that, and a clickable link suits a work-in-progress deck even when there's no image.

## Slack

Not a time signal — Slack is for **narrated progress** and **pointers to artifacts**.

1. `slack_search_*` for messages **authored by the person** within the range. **Public channels only — skip DMs** (privacy + noise).
2. Two things to pull out:
   - **Progress they put in their own words** — "shipped the empty states", "sent the spec to eng", "kicked off the audit". Often the cleanest statement of what moved.
   - **Links they dropped** — people post the strategy doc / PRD / Figma file in Slack. A posted link is a strong signal that artifact matters this week; follow it into the Drive / Figma steps. A doc that's *both* heavily edited and linked in Slack is almost certainly a real highlight.

## Calendar — ownership and anomalies, not attendance

This narrowly reverses the old "never touch the calendar" rule. We are **not** listing meetings, and a full calendar is **not** a sign of impact — attendance is the weakest signal here. `calendar-events-list` for the week, then look for two things only:

1. **Meetings the person *owned*.** Where they're the **organizer** — especially one-offs they set up — says far more than meetings they were merely invited to. Organizing a session is an act of driving something; sitting in a 28-person standup is not.
2. **Anomalies — things they *created* or carved out.** Out-of-the-norm blocks: a **workshop** they ran, a **working session** or **brainstorm** they scheduled, **project-specific focus time** they blocked. Titles like "workshop", "working session", "jam", "offsite", "focus" — strongest when *they* are the one who created the event.

**Drop the standing cadence** — daily standups, recurring team meetings, routine 1:1s. That rhythm isn't the story.

Treat all of this as a **weak signal of where attention pointed**, never as proof that anything moved. A long block or a session they ran is a *lead* to chase into the other sources — did a doc, PR, or Slack post come out of it? — not a highlight on its own. **Still never pull email.**

**Keep the payload small — request a narrow `fields` mask.** A full week of `calendar-events-list` returns the entire event objects (attendees, conferencing, reminders, recurrence blobs) and can blow past the tool's output limit — tens of thousands of characters dumped to a file you then have to re-read and parse. Since we only care about *ownership* and *anomalies*, ask for just those fields, e.g. `fields=items(summary,start,organizer(self,email),creator(self,email),recurringEventId,eventType)` with `singleEvents=true`. That keeps the response tiny and skips the file-and-parse detour entirely. (`recurringEventId` lets you drop the standing cadence; `organizer.self`/`creator.self` flag what they owned.)

## Google Drive — Docs, Slides, Sheets

What artifacts the person built or advanced this week.

1. `drive-files-list` filtered to files the person owns or last modified, with `modifiedTime` (and/or `createdTime`) in the range. Cover Docs, Slides, and Sheets.
2. **What "created or heavily edited this week" means in practice** — there is **no dwell-time / minutes-in-doc** field in the API, so this is a proxy, not a measurement:
   - **Created** = `createdTime` falls in the week (a brand-new doc they started).
   - **Edited** = `modifiedTime` in the week **and** the person is the `lastModifyingUser`.
   - **"Heavily"** = take the created/edited set, then **read the doc and classify it** — Strategy doc? PRD? Spec? Research synthesis? Deck? — and judge substance from the content (a one-line note is not a highlight; an evolving PRD is). *If* the Drive revisions API turns out to be reachable, a count of revisions-in-the-week is a stronger "heavily" measure — use it when present, but don't depend on it.
3. The classification *is* the highlight ("Developed the Q3 strategy doc"), and it corroborates the Slack and Calendar signals.

## Merging

Now triangulate. Cross the sources: a project that shows up in **several independent signals** — a session *and* a doc *and* a ticket *and* a meeting they ran — is a real highlight; one that appears in a single weak signal is a lead for the Confirm step, not a headline. Weight **what was produced** (shipped PRs, authored docs, decisions) above **where time was spent** (meetings, focus blocks). Don't tally counts into a ranking — form a judgment from where the signals converge.

Produce a small structured summary before drafting:

```
name: <person>
week_key: 2026-06-01
projects:
  - name: <project>
    bullets:
      - <concrete outcome>
      - <concrete outcome>
    visuals:
      - { type: "figma", label: "<screen name>", url: "<figma url>" }
      - { type: "screenshot", path: "<local png path>" }   # only if a preview was captured
```

Keep bullets to outcomes, not activity. "Decided final notification copy with PM" beats "had meetings about notifications."
