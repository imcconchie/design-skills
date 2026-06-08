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
2. For sessions in range, read the title/summary. Use `mcp__ccd_session_mgmt__search_session_transcripts` if you need to confirm what a session was about or find sessions by topic.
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

## Figma

Figma has no global "files I edited this week" endpoint, so keep this light:

- `mcp__figma-console__figma_list_open_files` — what's open now.
- `mcp__figma-console__figma_list_slides` / `figma_get_focused_slide` — if they're in a Figma Slides or design file relevant to the week.
- Capture clean file/frame URLs for anything clearly part of this week. These become the slide's visual links.

Don't guess at Figma activity you can't see — the Confirm step is where the person adds the Figma work that didn't surface.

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
