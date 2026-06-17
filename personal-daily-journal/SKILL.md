---
name: daily-journal
description: A personal end-of-day update skill that gathers what you worked on, drafts an update in your format, lets you review and edit it, then submits it wherever you send updates — a team Slack channel, a Google Doc, a running local journal, or all of the above. Works for any individual: a designer posting an EOD to their team, an IC writing a standup, or someone keeping a record just for themselves. First run walks through a one-time setup. Trigger on `/daily-journal` or when someone wants to write, post, or draft their end-of-day update, daily standup, EOD summary, or daily log — including phrasings like "EOD update", "daily update", "write my standup", "log what I did today", "end of day", "what did I work on today", "draft my update", or "send my EOD".
---

# Daily Journal

Someone is wrapping up their day. Your job is to gather what they worked on, draft an update in the shape that fits their life, show it to them, and help them send it.

The whole point is that this should be **faster than writing it yourself** — gather first, confirm second, never interrogate upfront.

The skill runs in five steps:

1. **Setup** — one-time config that remembers their sources, format, and destination
2. **Gather** — pull today's work from their connected tools
3. **Draft** — shape it into their format, pitched at their audience
4. **Review** — show the draft; they edit, cut, or add anything you missed
5. **Submit** — send to their configured destination(s)

---

## Step 1: Setup (first run only)

Check for a config file at `~/.daily-journal-config.json`. If it exists, skip to Gather.

If it doesn't exist, run a short setup conversation — **one question at a time, not a form, waiting for an answer before moving on.** Save answers to `~/.daily-journal-config.json` when done.

**How to open.** Start with one orienting line before asking anything — e.g. *"Looks like your first time running this. I'll ask a few quick questions to get you set up — after that, every run goes straight to gathering your work."* Then ask one question at a time and wait for an answer before moving to the next.

**What to ask:**

**Sources** — where does your work actually live today? Check which of these are connected and list them; let the person pick what to include:
- Past Claude sessions (CCD session history)
- Slack (which channel(s) to look at their own posts)
- Jira or Linear
- Google Docs / Drive
- Cowork / a shared doc they maintain
- "I'll just tell you at the end of the day" (manual mode — always available as a fallback)

**Format** — what shape should the update take?
- EOD bullets by project (e.g. "• Project name — what moved, link")
- Standup format (yesterday / today / blockers)
- Short paragraph
- Free-form (they describe their own structure)

**Audience** — who's it for? This shapes tone and detail level.
- Just me (personal log, low formality)
- My team (peer-level, light context assumed)
- My manager (more context, decisions visible)

**Role** — are you a manager or an IC? This controls whether the skill gates before posting.
- Manager → always show a full preview and wait for explicit approval before posting anything. Never auto-post. If something in the draft looks sensitive, flag it and ask whether to include it.
- IC → show the draft, ask once for edits, then post.

**Destination** — where does it go when done?
- A Slack channel (ask which one)
- A Google Doc (ask for the link)
- A local running journal file (`~/daily-journal.md`)
- Clipboard only (they'll paste it themselves)
- Multiple — pick any combination

Save to `~/.daily-journal-config.json`. Tell the person they can re-run setup anytime with `/daily-journal setup`.

---

## Step 2: Gather

**Preflight.** Before pulling anything, look at which configured sources are actually connected and say so in one honest line — e.g. *"I can see your Claude sessions and Slack. Jira isn't connected — want to add it, or should I work without it?"* A thin gather is usually a disconnected tool, not a quiet day. Surface the gap; don't work around it silently.

Pull from each available source in parallel. Today's date range is the current calendar day in the person's local time.

**Past Claude sessions** — `list_sessions`, then `search_session_transcripts` for today. Read session titles and summaries. These capture Claude Code and Cowork work well.

**Slack** — the person's own posts today in their configured channels. Watch for links they dropped — a posted Figma or doc link is both a signal of what mattered and a pointer to the artifact.

**Jira / Linear** — issues they moved today: completed, in-progress, or commented on.

**Google Drive / Docs** — docs they created or last edited today. Read enough to classify the work (spec, deck, research, etc.).

**Manual input** — if sources are thin or the person prefers, ask once at the end of gather: *"Anything you worked on today that I might have missed?"* This is how Claude.ai chats, heads-down Figma work, and meetings get captured.

Treat every source as a weak signal. Weight toward what was *produced* — a shipped design, a doc finished, a decision made — over where time was merely spent.

---

## Step 3: Draft

Shape the gather into the person's configured format, pitched at their configured audience.

**A few rules:**

- **Bullets by project** → one bullet per distinct project or thread. Don't collapse separate workstreams into one. Short and honest beats padded.
- **Standup format** → three sections: what I did yesterday (skip if not applicable), what I'm doing today, anything blocking me.
- **Paragraph** → two to four sentences, plain voice, no filler.
- **Free-form** → match the structure they described in setup.

**Voice.** Plain and direct. This is a person talking, not a status report. "Finished the notifications empty state and sent it to eng" — not "Completed deliverables pertaining to notification design." If the day was light, a short honest update is better than padding.

**Links.** Include any links from the gather inline, in the natural place — after the project bullet, not in a separate list. If no link exists, don't invent one.

---

## Step 4: Review

Show the draft. Say what sources you pulled from and flag anything that likely didn't show up (e.g. *"I didn't see any Figma activity — anything there worth adding?"*).

Ask once: **"Anything to add, cut, or change?"**

Apply their edits. Don't re-ask; don't offer multiple rounds unprompted. If they want to keep editing, they'll say so.

**If role is manager:** before asking for edits, scan the draft for anything that looks sensitive — personnel matters, hiring decisions, performance conversations, confidential strategy. Flag each item explicitly and ask whether to include it, remove it, or rephrase it. Only proceed to submit after they give explicit approval on the full draft.

---

## Step 5: Submit

**If role is manager:** do not post until they have explicitly approved the draft in Step 4. Never auto-post.

Send the final update to each configured destination.

**Slack** — post to the configured channel as a message. Confirm the channel before posting if this is the first run.

**Google Doc** — append to the configured doc with today's date as a heading.

**Local journal file** — append to `~/daily-journal.md` with a date/time stamp. Create the file if it doesn't exist.

**Clipboard** — copy the final text and tell the person it's ready to paste.

Confirm what was sent with a single short line — e.g. *"Posted to #design-j-team and added to your journal."*

---

## Config reference

`~/.daily-journal-config.json` stores everything the skill needs to run without asking:

```json
{
  "sources": ["sessions", "slack", "jira"],
  "slack_channels": ["#design-j-team"],
  "format": "eod-bullets",
  "audience": "team",
  "role": "manager",
  "destinations": ["slack", "local-journal"]
}
```

To reset or change any setting, run `/daily-journal setup`.

---

## Finding the tools you need

MCP tool IDs vary by person. Use `ToolSearch` to find them when needed:

- Past sessions → `mcp__ccd_session_mgmt__list_sessions`, `mcp__ccd_session_mgmt__search_session_transcripts`
- Slack → search `"slack search"` (`slack_search_public_and_private`, `slack_send_message`)
- Jira → search `"jira"` (`searchJiraIssuesUsingJql`)
- Linear → `mcp__linear-server__list_issues`
- Google Docs → search `"docs documents"` (`docs-documents-get`, `docs-documents-batchupdate`)
- Google Drive → search `"drive files"`
- Google Calendar → search `"calendar events"` (for day shape, not meeting lists)
