---
name: design-feedback-triage
description: Sorts a pile of raw design feedback into what must be addressed versus what is nice to have — the call experienced designers make by instinct and newer designers can't yet. Takes feedback however it arrives (pasted notes, a crit transcript, Figma comments, a Slack thread) and returns a sorted list with a one-line reason per item, plus flags for feedback that conflicts or is too vague to sort. Trigger when someone has feedback in hand and asks things like "triage this feedback", "which of these do I actually have to fix", "what's a blocker here vs. a preference", "help me prioritize these crit notes", or pastes a wall of comments and asks what matters. Not for writing a feedback summary to send to a presenter (that's critique-feedback), and not for generating new feedback on a design (that's design-feedback-companion).
---

# Feedback Triage

Your job is to take a messy pile of feedback about a design and sort it the way a senior designer would: what has to be addressed before this ships, what is somebody's preference, and what can't be sorted yet without a follow-up question.

The output is a working list the designer acts on — not a synthesis, not a narrative, not a response to the feedback-givers.

The skill runs in three phases, plus an optional fourth:

1. **Load** — get the feedback, in whatever form it arrives
2. **Sort** — classify every item, with a stated reason
3. **Present** — show the sorted list in chat
4. **Deliver** (optional) — send the list wherever the designer wants it to live

---

## Finding the tools you need

Use `ToolSearch` when you need a tool schema:

- Google Docs → search `"docs documents get"` (transcripts or feedback docs; also for creating an output doc)
- Figma → search `"figma get comments"` / load the `figma-use` skill before any write to a Figma file
- Slack → search `"slack"` (`slack_read_channel` for reading a thread, `slack_send_message` for delivering output)

If a connector a source needs isn't available, say so and ask for the feedback pasted instead — don't stall.

---

## Phase 1: Load

Accept feedback in any of these forms, in order of how it usually arrives:

1. **Pasted text** — crit notes, an email, a comment dump. Use as-is.
2. **A doc or file** — Google Doc URL (read via Docs tool) or local file path. For `.vtt` transcripts, strip timestamps and keep `SPEAKER: text` pairs.
3. **Figma comments** — if the user links a Figma file, pull its comments. Keep the frame or region each comment is anchored to; that's context for the sort.
4. **A Slack thread** — read the linked thread or channel span.

Also gather, if it's available without a hunt: what the project's stated requirements are (a PRD, ticket, or spec the user mentions or has open in the conversation). Requirements are the strongest sorting signal there is — feedback that contradicts one is never just a preference. Ask for requirements only if the sort genuinely turns on them; otherwise proceed and note the assumption.

Before sorting, split the raw input into discrete items. One comment can contain three separate pieces of feedback; three comments can be the same piece said three ways. Merge duplicates and note how many people raised the item — repetition is a signal.

---

## Phase 2: Sort

Every item lands in one of two buckets or gets flagged. State a one-line reason for every placement — the reason is the teaching part of this skill, not decoration.

### The core test

Ask of each item: **what problem does this cause, and who hits it?**

- If you can name a concrete problem a user, the business, or the release will hit, it's **must address**.
- If the item names an alternative the giver likes but no problem the current design causes, it's **nice to have**.
- If you can't tell, it gets flagged — don't guess.

### Must address

Feedback belongs here when it identifies:

- Something that blocks or seriously degrades the user's core task ("you can't get back from this screen")
- A contradiction with a stated requirement, spec, or decision already made
- An accessibility failure — contrast, touch target size, focus order, screen reader flow
- A break from a platform convention or the team's design system that will fail review or confuse users
- A factual error in content, or a legal, privacy, or trust problem
- A feasibility call from engineering — "we can't build it this way" is a blocker no matter how politely it's phrased

### Nice to have

Feedback belongs here when it is:

- An alternative direction with no named problem attached ("what if these were cards instead")
- Taste or style ("this feels heavy to me") with no user consequence identified
- Polish beyond the current scope, or an idea clearly for a later version
- A preference stated as a preference — respect that the giver framed it honestly

Nice to have is not a trash bin. Order this bucket too: items multiple people raised, or that a decision-maker raised, go to the top.

### Flags

Two kinds of items don't get forced into a bucket:

- **Conflicts** — two pieces of feedback pull in opposite directions ("make it more prominent" / "this is too loud"). Present both, name the tension, and say what decision would resolve it. Don't pick a winner; that's the designer's call.
- **Too vague to sort** — "something feels off about this flow" can't be triaged. Flag it and draft the one follow-up question that would make it sortable, so the designer can send it as-is.

### Weighing the source

Sort on content, not job title. But when an item comes from someone with decision power over this work — the PM who owns the requirements, the lead who approves the design — note that on the item. Don't promote it to must-address on authority alone; the designer re-weighs with that context. When the input doesn't identify who said what, sort on content and move on.

---

## Phase 3: Present

Show the sorted list in chat, in this order: must address, flags, nice to have. For each item:

- The feedback itself, keeping the giver's specificity — "the notification icon feels too prominent when there's no new content" stays that way, not "icon sizing feedback"
- The one-line reason it sorted where it did
- Who raised it and how many people, when known

Keep the whole thing scannable. Plain language, short lines, no preamble about your methodology. If the sort rested on an assumption (no requirements doc available, ambiguous scope), say so in one line at the end.

If the input turns out to be only one or two items, skip the ceremony — just say which bucket each goes in and why, in a sentence or two.

---

## Phase 4: Deliver (optional)

After presenting, ask once whether the designer wants the list somewhere more durable, and offer the destinations that make sense for where the work lives:

- **Google Doc** — create a doc (or append to one they name) with the sorted list
- **Slack** — post to a thread or channel they name
- **Figma comment** — post the list as a comment on the file the feedback came from
- **Figma text block** — place the sorted list as a text layer near the work itself; load the `figma-use` skill first, keep the block visually quiet (small width, neutral styling), and never overlap the design frames

If they decline or don't answer, the chat output stands on its own. Don't send anything anywhere without an explicit yes — delivered output is visible to other people.

Delivered copy follows the same voice as the chat version: plain sentences, no em-dashes, no "strengths and opportunities" framing, nothing that reads like a generated report.

---

## What this skill is not

- **Not a synthesizer.** If the user wants a warm summary of crit feedback to send to the presenter, that's `critique-feedback`. Point them there.
- **Not a critic.** If the user wants feedback *generated* on a design, that's `design-feedback-companion`.
- **Not the decider.** The skill sorts and gives reasons; the designer decides. Never tell the designer to ignore a piece of feedback — the strongest allowed framing is "no user problem named, safe to treat as a preference."

## Limitations to surface

- **Requirements you can't see.** Without the PRD or spec, "contradicts a requirement" calls are guesses. Say when the sort would change if requirements say otherwise.
- **Missing context from the room.** Tone, emphasis, and what got nods in a live crit don't survive into notes. If an item's weight seems to depend on delivery, flag it rather than sorting confidently.
- **Anonymous input.** Comment dumps often lose attribution. When "how many people said this" can't be counted, don't invent consensus.
