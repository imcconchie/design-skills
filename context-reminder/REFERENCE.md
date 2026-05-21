# Context Reminder — design notes

This file is **only** for when the agent needs a refresher on the *spirit* of the skill. The main SKILL.md is the operational spec. Read this if you're unsure whether something should be captured, or what tone the file should have.

## The problem this solves

Someone starts a session with a clear goal. An hour in — or a day later, after a meeting and two other projects — they come back and can't remember where they were in reaching it. Not what code was running, but: *what was I actually trying to accomplish, and how far did I get?*

This skill holds the answer. The core is a single goal anchor: what the user set out to do at the start of a session, maintained at the feature and decision level — not the play-by-play. When they return, they see where they are in that work at a glance.

The secondary piece is loose threads — a place to park fleeting thoughts mid-flow so they don't evaporate ("oh, the spacing on that card is off") — available as an optional preview alongside the anchor.

That's the whole skill. It is intentionally tiny.

## What this IS

- A goal anchor: where you are in the work you set out to do, at the feature/decision level
- A quick "where was I?" answer on return — after a context switch, a meeting, or a new session
- A secondary capture inbox for fleeting thoughts (loose threads), available as an optional preview
- Optimized for low friction — returning to context should take one glance; capturing a thought should take one line

## What this is NOT

- A planner, roadmap, or to-do list (no "next steps" section)
- A build log or activity diary
- An analysis tool. **Claude does not synthesize the user's work and add structured notes.** Only the user's own jottings (and a single goal anchor line) belong in the file. If you find yourself drafting bullet points summarizing what got done, stop — that's not what this is.

## Why loose threads must stay verbatim

The loose threads section holds the user's jottings — the sticky-note thoughts they wanted to preserve. Capture them in **their own voice**, close to verbatim. Do not synthesize. Do not restructure. Do not editorialize. Do not add your own observations.

- User says: *"the card spacing feels off on mobile"* → write exactly that.
- User says: *"we should come back to the empty state later"* → write *"Come back to the empty state"* (light tense fix is fine; the substance is theirs).
- User says: *"don't let me forget to ask Yael about the icon set"* → write *"Ask Yael about the icon set."*

**Never write something here just because you think it's relevant.** If the user didn't say it, it doesn't belong. The cleanest test: would the user recognize this as something *they* said? If not, drop it.

## Why "Where you're at" has to stay at altitude

It answers: *where am I in reaching the goal I set at the start of this work?* Pitched at the feature and decision level — not what tool calls ran, not what files changed, but what was being built and where that stands.

The test: if a teammate read this without seeing the chat, would they understand what was being built and roughly where it is? If yes, it's the right altitude.

Examples:

- ✅ *"Figuring out the right empty state for the notification settings page"*
- ✅ *"Calibrating the context-reminder skill down to a sticky-note replacement"*
- ❌ *"Implementing v2 of the settings module with refactored persistence layer"* (jargon)
- ❌ *"Sprint 3, task 4.2: empty state designs"* (project-mgmt formality)

## What NOT to do

- **Do not synthesize the user's work** into "what's working so far" or similar structured ledgers. The user's captures are the content; your analysis is not.
- **Do not add your own observations** as if they were the user's. If you noticed something during the work, that's your observation — not a captured note.
- **Do not suggest "what's next."** This skill does not prescribe future work.
- **Do not over-edit captured text.** Light tense corrections are fine; rephrasing is not. The user should recognize their own voice in the file.
- **Do not capture every off-topic remark.** Only sticky-note-shaped statements. Random conversation is not for capture.

## Future evolution

A later version could expose a small static HTML dashboard rendered from these context files — one tile per project showing the latest snapshot and a few recent noted items — served via `preview_start` alongside the Claude Code session. The markdown format already supports it. *(This is the user's idea, from her first message — not invented by Claude.)*
