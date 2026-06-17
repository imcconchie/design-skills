---
name: critique-leaderboard
description: Evaluates design critique participation — who signed up, who actually showed, and who showed work — by reading a signup sheet or Slack channel and cross-referencing Zoom meeting transcripts. Produces a tiered participation summary a manager or team lead can use to celebrate high participants and coach or nudge the quiet ones. Trigger whenever someone wants to see critique attendance, check who's been showing up to crit, understand participation patterns, or get a nudge list for follow-up. Phrasings like "who's been coming to critique", "critique participation check", "who hasn't shown work lately", "prep my crit nudge list", or "who's a crit regular" should all trigger this skill.
---

# Critique Participation

Your job is to cross-reference two data sources — a signup list and meeting transcripts — and produce a participation picture a manager can act on without further digging.

The output has two uses: **celebrate** the people who show up consistently and share their work, and **coach or nudge** the people who are quiet or absent. Don't frame the report as a performance review — frame it as a participation snapshot that makes the invisible visible.

The skill runs in three phases:

1. **Roster** — pull the invite list from the recurring calendar event. This is the canonical list of people the skill evaluates.
2. **Gather** — pull signups from the configured source and transcripts from Google Drive or Glean.
3. **Reconcile** — match names across sources and build the participation picture.
4. **Report** — show the tiered summary. Let the manager decide what to do with it.

## Finding the tools you need

This skill uses tools whose exact IDs differ per person. Use `ToolSearch` when you need a tool schema:

- Google Calendar → search `"calendar events"` (`calendar-events-list`, `calendar-events-instances`) (for reading the recurring invite's attendee list)
- Google Sheets → search `"sheets spreadsheets values"` (for reading the signup sheet)
- Google Drive → search `"drive files"` (for finding and reading transcript files)
- Glean → search `"glean search"` (fallback for transcripts: `app:zoom` or keyword search for meeting names)
- Slack → search `"slack"` (`slack_read_channel`, `slack_search_public_and_private`) (if signups live in Slack)
- Google Docs → search `"docs documents get"` (if transcripts are stored as Docs)

## Config

Read `config.json` before starting. Key fields:

- `critique_name` — what the meeting is called, matching the Google Calendar event title exactly (e.g. `"Design Critique"`)
- `signup_source` — type (`sheet` or `slack`) and a URL or channel ID
- `transcript_source` — type (`drive` or `glean`) and a folder URL or ID
- `required_presenters` — optional list of names marked as expected to show work (a future-facing hook; leave empty for now)
- `lookback_weeks` — how many weeks to evaluate (default: 4)

If `config.json` is missing or empty, surface a short setup prompt (see [Setup](#setup)) before proceeding.

## Phase 1: Roster

**The calendar invite is the roster, not an attendance signal.** Pull the attendee list from the recurring critique event using `calendar-events-list` or `calendar-events-instances` — you only need one instance (the most recent) to get the invite list. Don't look at RSVPs or response statuses. The people on the invite are the people this skill tracks.

Match each invitee's email against team members in `config.json` (or inherited from `weekly-update/config.json`). Anyone whose email doesn't match a known team member is a guest — note them in a `guests` list but don't include them in the participation report unless they appear in `allowed_guests`. Surface the guest list at the end of the report so the manager can decide whether anyone on it should be added to `allowed_guests` for tracking.

This roster becomes the ground truth for "who should we be evaluating." Someone not on the invite isn't expected to participate — don't flag them as absent.

## Phase 2: Gather

### Signups

**If `signup_source.type` is `sheet`:** Read the signup sheet using the Google Sheets tool. Expect a table with at minimum columns for Date, Name, and optionally Project. Be tolerant of loose formatting — people use different column names, merge cells, leave gaps. Pull all rows in the lookback window. Each row is a signup event: `{date, name, project?}`.

**If `signup_source.type` is `slack`:** Read the channel using `slack_read_channel`. Look for messages that are signup-shaped: a date mention, a name, optionally a project. People post these informally — "I'll bring something on June 10" or "Signing up — Jasmine — notifications project." Parse what you can; flag ambiguous posts rather than guessing. Each parsed post is a signup event: `{date, name, project?}`.

In both cases, normalize names to first-last (strip extra spaces, handle nicknames if you can). Match against the roster built in Phase 1.

### Transcripts

Transcripts are the ground truth for who actually showed up and who showed work.

**If `transcript_source.type` is `drive`:** Search the transcript folder for files whose names contain `critique_name` and fall within the lookback window. Zoom transcripts are typically `.vtt`, `.txt`, or `.docx` — accept all three. For each file:
1. Read the content.
2. Extract **speaker names** — anyone who speaks was present.
3. Look for **work-showing signals**: phrases like "let me share my screen", "here's what I've been working on", "this is the design for", "I wanted to show", "presenting", or a designer being directly introduced ("Jasmine, want to kick us off?"). A speaker saying these things showed their work. A speaker who only asked questions or responded was present but didn't show work.

**If `transcript_source.type` is `glean`:** Search Glean with `app:zoom "[critique_name]"` filtered to the lookback date range. Read each result to extract speakers and work-showing signals the same way.

If transcripts aren't accessible, surface this clearly and proceed with signups-only — the report will show who signed up but note that attendance couldn't be verified.

## Phase 3: Reconcile

For each critique session in the lookback window, build a session record:

```
session: {
  date,
  signups: [name, ...],
  attendees: [name, ...],        // appeared in transcript
  presenters: [name, ...],       // showed work
  no_shows: signups - attendees, // signed up but no transcript appearance
  surprise_attendees: attendees - signups  // attended without signing up
}
```

Then roll up across sessions for each person on the roster:

```
person: {
  name,
  required_presenter,       // from config — reserved for future use
  sessions_signed_up,
  sessions_attended,
  sessions_presented,
  last_attended,
  last_presented,
}
```

**Name matching:** Roster names have email addresses — use those to match against signup names and transcript speaker names (first name + last-name initial as fallback). Flag anything you couldn't reconcile rather than guessing.

## Phase 4: Report

Show the participation summary in plain language. Three tiers:

### Stars
People who both show up regularly AND share their work regularly. To qualify: attended ≥ 75% of sessions in the lookback window AND presented in ≥ 3 sessions. One or two presentations is active participation, not a star pattern — the bar is consistent, habitual sharing. If nobody meets it yet, omit the section rather than awarding it to the top scorer.

### Regulars
People who show up but haven't shown work recently (last presented > 4 weeks ago, or never). Present but quiet. Not a problem to flag — just worth noticing.

### Gaps
- **Signed up, didn't show**: signed up but no transcript appearance.
- **Drifted away**: on the roster, was active earlier in the lookback window, hasn't shown up recently.
- **Never participated**: on the roster but no signups or transcript appearances across the whole lookback window.

### Format

```
Critique Participation — [date range]
[N] sessions | [N] people on the invite

Stars (showing up + showing work)
  Jasmine Christensen — 6/8 sessions, showed work 4×
  ...

Regulars (present, not showing work lately)
  Hugo Broche — 3/4 sessions, last showed work [date]
  ...

Gaps
  Signed up, didn't show
    Sara De Lira — missed June 10, June 3
  Drifted
    Cait Osbahr — hasn't appeared since [date]
  Absent
    [name] — no signups or appearances in [N] weeks

Unmatched names in transcripts (couldn't tie to someone on the invite):
  "jess" (June 10), "mike" (June 3)

Guests on the invite (not tracked):
  external@example.com, partner@vendor.com
  → Add any of these to allowed_guests in config to include them next time.
```

After the report, offer one line: *"Want me to draft a nudge message for the gap list, or a note to call out the stars?"*

Don't auto-draft anything. Let the manager decide.

### Leaderboard widget

After the text report, render a visual leaderboard using `show_widget`. Build the HTML from the reconciled data — do not hardcode values.

**Dot encoding per person per session:**
- `0` — not present (empty circle with outline)
- `1` — attended (gray filled circle, same tone as the outline)
- `2` — showed work (Yahoo purple `#7D2EFF` filled circle)
- `3` — OOO / approved absence (gray filled circle with a × mark)

**Tier assignment:**
- `star` — attended ≥ 75% of sessions AND presented in ≥ 3 sessions
- `active` — presented in ≥ 1 session
- `regular` — attended at least once, never presented
- `gap` — no appearances in the lookback window

**OOO detection:** If you found an outOfOffice calendar event for a person on a given session date (or they appear in `skip_dates` in config), encode that session as `3` instead of `0`. This excludes it visually and removes it from the denominator when calculating their attendance rate.

**Widget template** — populate `SESSIONS` with the actual session dates (e.g. `["4/28","5/19","5/26"]`) and `PEOPLE` with one object per person sorted by tier then by sessions_presented descending:

```html
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600&display=swap');
.ldr{font-family:'Inter Tight',sans-serif;padding:0 0 1rem;}
.ldr-head{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:1.5rem;gap:1rem;}
.ldr-title{font-size:15px;font-weight:600;color:var(--color-text-primary);letter-spacing:-0.01em;}
.ldr-sub{font-size:12px;color:var(--color-text-secondary);margin-top:2px;}
.ldr-legend{display:flex;gap:14px;align-items:center;flex-shrink:0;}
.leg-item{display:flex;align-items:center;gap:6px;font-size:11px;color:var(--color-text-secondary);}
.leg-dot{width:12px;height:12px;border-radius:50%;flex-shrink:0;}
.leg-dot-empty{width:12px;height:12px;border-radius:50%;border:1.5px solid #ddd;flex-shrink:0;}
.section-label{font-size:10px;font-weight:600;letter-spacing:.08em;color:var(--color-text-tertiary);text-transform:uppercase;margin:1rem 0 .25rem;padding:0 4px;}
.row{display:flex;align-items:center;padding:6px 4px;border-radius:8px;}
.row:hover{background:var(--color-background-secondary);}
.row-person{display:flex;align-items:center;gap:8px;width:230px;flex-shrink:0;}
.avatar{width:28px;height:28px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:10px;font-weight:600;flex-shrink:0;color:#7D2EFF;background:rgba(125,46,255,.1);}
.pname{font-size:13px;font-weight:500;color:var(--color-text-primary);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:130px;}
.badge{border-radius:9999px;font-size:10px;font-weight:500;padding:2px 8px;flex-shrink:0;white-space:nowrap;}
.badge-star{background:#7D2EFF;color:#fff;}
.badge-active{background:rgba(125,46,255,.12);color:#7D2EFF;}
.badge-regular{background:var(--color-background-secondary);color:var(--color-text-secondary);}
.badge-gap{background:var(--color-background-secondary);color:var(--color-text-tertiary);}
.dots{display:flex;flex:1;}
.dcol{width:calc(100%/VAR_SESSION_COUNT);display:flex;justify-content:center;align-items:center;}
.dot{width:14px;height:14px;border-radius:50%;}
.dot-0{background:transparent;border:1.5px solid #ddd;}
.dot-1{background:#ddd;}
.dot-2{background:#7D2EFF;}
.dot-3{background:#ddd;display:flex;align-items:center;justify-content:center;}
.dot-3::after{content:'×';font-size:9px;font-weight:700;color:#999;line-height:1;}
.hdr-row{display:flex;margin-bottom:4px;}
.hdr-spacer{width:230px;flex-shrink:0;}
.hdr-dates{display:flex;flex:1;}
.col-hdr{width:calc(100%/VAR_SESSION_COUNT);display:flex;justify-content:center;}
.col-hdr-txt{font-size:10px;color:var(--color-text-tertiary);font-weight:500;}
.divider{height:0.5px;background:var(--color-border-tertiary);margin:.5rem 0;}
</style>

<div class="ldr">
  <div class="ldr-head">
    <div>
      <div class="ldr-title">VAR_CRITIQUE_NAME</div>
      <div class="ldr-sub">VAR_DATE_RANGE &nbsp;·&nbsp; VAR_SESSION_COUNT sessions</div>
    </div>
    <div class="ldr-legend">
      <div class="leg-item"><div class="leg-dot" style="background:#7D2EFF;"></div>Showed work</div>
      <div class="leg-item"><div class="leg-dot" style="background:#ddd;"></div>Attended</div>
      <div class="leg-item"><div class="leg-dot-empty"></div>Not present</div>
      <div class="leg-item"><div class="leg-dot" style="background:#ddd;display:flex;align-items:center;justify-content:center;font-size:8px;font-weight:700;color:#999;">×</div>OOO</div>
    </div>
  </div>
  <div class="hdr-row">
    <div class="hdr-spacer"></div>
    <div class="hdr-dates" id="ldr-dates"></div>
  </div>
  <div class="section-label" id="lbl-star">Stars</div>
  <div id="tier-star"></div>
  <div class="divider" id="div-star"></div>
  <div class="section-label">Active</div>
  <div id="tier-active"></div>
  <div class="divider"></div>
  <div class="section-label">Regular</div>
  <div id="tier-regular"></div>
  <div class="divider"></div>
  <div class="section-label">Gap</div>
  <div id="tier-gap"></div>
</div>

<script>
const SESSIONS = VAR_SESSIONS_ARRAY;
const PEOPLE = VAR_PEOPLE_ARRAY;
const LABELS = {star:'Star',active:'Active',regular:'Regular',gap:'Gap'};
const hdrs = document.getElementById('ldr-dates');
SESSIONS.forEach(s => { hdrs.innerHTML += `<div class="col-hdr"><span class="col-hdr-txt">${s}</span></div>`; });
function row(p) {
  const dots = p.dots.map(d => `<div class="dcol"><div class="dot dot-${d}"></div></div>`).join('');
  return `<div class="row"><div class="row-person"><div class="avatar">${p.initials}</div><span class="pname">${p.name}</span><span class="badge badge-${p.tier}">${LABELS[p.tier]}</span></div><div class="dots">${dots}</div></div>`;
}
['star','active','regular','gap'].forEach(t => {
  const el = document.getElementById('tier-' + t);
  PEOPLE.filter(p => p.tier === t).forEach(p => { el.innerHTML += row(p); });
});
if (!PEOPLE.some(p => p.tier === 'star')) {
  document.getElementById('lbl-star').style.display = 'none';
  document.getElementById('div-star').style.display = 'none';
}
</script>
```

Replace `VAR_CRITIQUE_NAME`, `VAR_DATE_RANGE`, `VAR_SESSION_COUNT`, `VAR_SESSIONS_ARRAY`, and `VAR_PEOPLE_ARRAY` with real values from the run. Initials are the first letter of first name + first letter of last name, uppercased.

**After rendering the widget inline, do two more things:**

1. **Write the HTML to the stable file** so the hosted page reflects the latest run:
   - Use the `Write` tool to save the full HTML (a complete `<!DOCTYPE html>` page wrapping the widget) to `~/critique-leaderboard-preview/index.html`
   - The preview server at `http://localhost:8085` will serve it immediately — no restart needed

2. **Update the signup doc with a link** so the leaderboard is one click away from the doc the team already has open:
   - Read the signup doc using the Google Docs tool (`docs-documents-get`)
   - Check whether the first paragraph already contains the text `Participation —`
   - If it does: replace that paragraph's text in place using `docs-documents-batchupdate` with a `deleteContentRange` + `insertText` pair targeting that paragraph's start index
   - If it doesn't: insert a new paragraph at index 1 (the very top of the doc body)
   - The text to insert: `Participation — updated [Month Day] · localhost:8085`
   - Keep it a single line. Don't add a heading style — plain body text at the top is enough.

   The line should always reflect the most recent run date, not accumulate history. This is a "current state" marker, not a log.

## Voice

Honest but warm. Participation data is sensitive — people have bad weeks, people are scared to show work. The report is a tool for the manager, not a scorecard to paste into Slack.

- Gaps: describe facts, not judgments. "Hasn't appeared in 3 weeks" not "missed 3 sessions."
- Don't editorialize. No "surprisingly" or "concerning." Just the picture.
- Stars: be specific. "Showed work 3 of 4 sessions" is more useful than "very active."

## Setup

If `config.json` is missing or empty, surface a short setup prompt rather than erroring:

```
To run critique participation, I need a couple of things:

1. What's the exact name of the recurring meeting on Google Calendar?
   (I'll pull the invite list from there.)

2. Where do signups live?
   A Google Sheet (share the URL) or a Slack channel (share the channel name)?

3. Where are the Zoom transcripts?
   A Google Drive folder (share the folder URL) or should I search Glean?
```

Wait for answers, then write a `config.json` for future runs.

## Limitations to surface

- **Transcript quality varies.** Zoom doesn't always catch quiet voices or late joiners. Someone present but silent won't show up in a transcript — they'd need to have signed up to be counted as attending.
- **No transcripts = signups only.** If transcripts aren't accessible, the report shows signup patterns only, not actual attendance. Say so clearly.
- **Name ambiguity in transcripts.** First names only mean some speakers can't be matched to a roster name. Surface unmatched names rather than guessing.
- **Guests are manual.** The `allowed_guests` list is the only way to track non-team regulars. Surface the guest list at report time so the manager can decide who to add.
