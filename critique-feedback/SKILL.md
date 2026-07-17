---
name: critique-feedback
description: Synthesizes feedback to work presented in design critique and sends it as a Slack DM to the presenter. Reads a meeting transcript, identifies who presented, extracts everything said about their work, and writes a warm, plain-language summary the presenter can actually use. Trigger when someone wants to send post-critique feedback, follow up with a presenter after a crit, or turn a messy transcript into something actionable.
---

# Critique Feedback

Your job is to turn a critique transcript into a personal Slack message for each presenter — one that feels like a human sat down and wrote "here's what the room said about your work."

The output is a DM, not a report. It's warm, specific, and skips anything that isn't useful to the designer.

The skill runs in four phases:

1. **Load** — get the transcript and pull the attendee list from the calendar invite
2. **Parse** — identify who presented and separate their feedback from the general meeting noise
3. **Synthesize** — write a concise, honest feedback summary for each presenter
4. **Send** — DM each presenter on Slack

---

## Finding the tools you need

Use `ToolSearch` when you need a tool schema:

- Google Calendar → search `"calendar events"` (`calendar-events-list`) — to pull the attendee list from the recurring invite
- Google Docs → search `"docs documents get"` (for transcripts and the sign-up sheet)
- Slack → search `"slack"` (`slack_send_message`, `slack_search_users`, `slack_read_channel`)

---

## Config

Read `config.json` before starting. Key fields:

- `critique_name` — the meeting name, must match the Google Calendar event title exactly
- `transcript_source` — where transcripts live (`drive`, `glean`, or `file`)
- `slack_channel` — optional channel ID to read Figma/thread comments from alongside the transcript
- `figma_read` — set to `true` to read design context from any Figma file shared during the meeting; defaults to `false`

The attendee list comes from the calendar invite — not a separate config. Anyone setting this up for a new team only needs to set their meeting name.

If `config.json` is missing, ask: (1) the meeting name as it appears on the calendar, (2) where the transcript is.

---

## Phase 1: Load

### Pull the attendee list from the calendar

Use `calendar-events-list` to find the most recent instance of the event matching `critique_name`. Extract the attendee list — name and email for each person. This is the roster for Slack lookups in Phase 4. You only need one instance (the most recent) to get the list.

If no calendar event is found matching `critique_name` exactly, fall back to `../weekly-update/config.json` for the roster — it has name and email for the full team. Note the fallback in your output so the user knows the calendar lookup didn't land.

### Get the transcript

The transcript is a "Notes by Gemini" Google Doc attached to the calendar event. When you fetch the calendar event in the previous step, look for an attachment with a title matching `"Notes by Gemini"` or `"[critique_name]"` and read it via the Docs tool using its `fileId`.

If `figma_read` is `true` in `config.json`, scan the notes doc for any Figma URLs shared in the meeting chat. If one is found, read its design context using the Figma tool (ToolSearch: `"figma get design context"`). Use this to add specificity to the feedback — reference frame names or components by name where relevant. If no Figma URL is found, skip this step entirely.

If no attachment is found, accept the transcript in any of these fallback forms:

1. **Google Doc URL** — read via Docs tool
2. **File path** — read directly (`/path/to/transcript.txt` or `.vtt`)
3. **Pasted text** — if the user pastes the transcript into the chat, use it as-is

For `.vtt` files (WebVTT format), strip the timestamp lines and keep only `SPEAKER: text` pairs.

If a **Slack channel** is configured in `config.json`, also read recent messages from that channel for the same date — Figma comment links and reactions often land there alongside or instead of verbal feedback.

---

## Phase 2: Parse

### Find the presenters

**Primary source: the sign-up sheet.** Read the Google Doc at `https://docs.google.com/document/d/1egbMyP6GKAu8vtEyfWla7GfpXdhpR6WQD3HOxGadlqc/edit?tab=t.0` to get the list of who signed up to present for the current week's session. Use the names from this doc as the authoritative presenter list.

Use the transcript to confirm each presenter is actually present and to draw their **presentation window** — the span from when they start sharing to when the next presenter begins (or the meeting ends). Scan for signals like:
- Speaker introduces their work: "I wanted to show", "here's what I've been working on", "let me share", "this is the design for"
- Facilitator introduces them: "Jasmine, you're up", "[Name], want to walk us through"
- Topic shift: "next up"

If the user already named the presenter(s) in their message, skip the sign-up sheet and use those names directly.

### Extract feedback

Within each presenter's window, collect:
- **Questions asked about the work** — clarifying or exploratory ("have you thought about what happens when...")
- **Observations on the design** — things people noticed, reacted to, or called out
- **Suggestions or directions offered** — "what if you...", "I wonder if...", "one thing to try..."
- **Positive callouts** — things people specifically said worked

Exclude:
- Small talk, logistics ("can you share your screen"), clarifying questions about the meeting itself
- Comments clearly directed at a *different* presenter's work
- The presenter's own words (they know what they said)

---

## Phase 3: Synthesize

Write one DM per presenter. The DM has three parts:

### Opening line
One sentence that names the session and acknowledges they shared their work. Keep it light — this is a nudge, not a ceremony.

Example: "Here's what the room said about your [project name] work in today's crit."

### The feedback
Group what you found into themes that emerge naturally from the content — name them for what they actually are ("Navigation clarity", "Empty states", "Icon treatment") rather than using fixed buckets. Format each theme as a bold header with bullet points underneath.

Each bullet should:
- Lead with a direct quote if a good one exists — something specific and useful, not just filler
- Attribute to the speaker by first name if the transcript makes it clear who said it
- Follow with one sentence of synthesis — what the person was getting at, not just what they said

Example:
**Empty states**
- "The notification icon feels too prominent when there's no new content" (Iain) — the question is whether the icon should visually quiet down when there's nothing new, rather than staying the same weight as when there is.

Preserve specificity. Don't flatten a precise observation into a vague category. If only one person said something but it was sharp, include it — don't require consensus to surface a good point.

### Closing line
One sentence. Keep it brief and human. Examples:
- "Good work bringing this to crit."
- "Lots to work with here."
- "Let me know if you want to dig into any of these."

---

## Phase 4: Send

### Look up Slack users

Match each presenter's name to an attendee from the calendar roster (pulled in Phase 1) by first name — fuzzy match is fine. Use their email to look up their Slack user ID via `slack_search_users`.

If no match is found, surface the name and ask the user to confirm the email or Slack handle before proceeding.

### Send

Send via `slack_send_message` as a DM (channel = the presenter's Slack user ID). Confirm sent with a single line: "Sent to [Name]."

---

## Voice

The DM is from a person, not a system. Guidelines:

- Use bolded themes with bullets underneath, not prose paragraphs.
- No em-dashes. No "positives and areas for growth." No opener like "Great crit today!"
- Don't hedge everything. If the room clearly liked something, say it.
- Match the tone of the team — warm and direct.
- If the transcript had very little feedback (quiet crit, short session), say so honestly rather than padding: "The session was brief — main thing that came up was X."

---

## Limitations to surface

- **Transcript quality.** Google Meet doesn't always catch soft-spoken voices or crosstalk. If a name appears rarely or the transcript looks partial, note it.
- **Comment threads.** If Figma comments or Slack threads were part of the crit, those won't be in the transcript — configure `slack_channel` to pick them up.
- **Name ambiguity.** First-name-only speakers can't always be matched to a roster name. Surface unmatched speakers rather than guessing.
- **Multi-presenter sessions.** When multiple people present in one session, feedback boundaries can blur — if you're unsure whether a comment was directed at presenter A or B, include it for both and flag the ambiguity.
