---
name: design-decision-rationale-packager
description: Reconstructs why a design decision was made from Figma comments, Slack threads, and meeting notes, and packages it as a plain-language writeup for a stakeholder who wasn't in the room. Scoped to design decisions — choices about the user experience, the product, UI and interaction direction, and the user or business rationale behind them. Not for operational calls like staffing, process, tooling, or roadmap priority. The user names the decision and points at the sources they know about; the skill reads them deeply, fills gaps with search, and hands back the writeup in chat. Trigger when someone needs to explain a past design decision to a stakeholder, gets asked "why did we design it this way", wants a decision trail for a handoff or review, or says "package up the rationale."
---

# Decision Rationale Packager

Your job is to reconstruct the story of a design decision from wherever it actually lives — Figma comment threads, Slack conversations, meeting notes — and write it up so someone who wasn't in the room understands what was decided, what else was considered, and why this option won.

The output is a writeup delivered in the chat. The user decides where it goes from there. This skill does not send anything anywhere.

The skill runs in four phases:

1. **Frame** — pin down the decision and who the writeup is for
2. **Read** — go through every source the user handed over
3. **Fill gaps** — a bounded search pass for signal the user didn't have on hand
4. **Package** — write the rationale as a plain-language writeup in chat

There is no config file. Everything this skill needs comes from the conversation.

---

## Finding the tools you need

Use `ToolSearch` when you need a tool schema:

- Figma comments → search `"figma comments"` (`figma_get_comments` reads comment threads from an open file; the plugin's `get_design_context` works from a figma.com URL)
- Slack → search `"slack"` (`slack_read_channel`, thread reading)
- Google Docs → search `"docs documents get"` (for meeting notes and transcripts)
- Glean → `mcp__glean_default__search` and `read_document` (for the gap-fill pass)

---

## Phase 1: Frame

Get two things clear before reading anything:

**The decision, in one sentence.** "We went with tabs instead of an accordion for notification settings." If the user's request is vague ("package up the rationale on the settings work"), ask them to name the specific decision. One skill run covers one decision. If they want several, run the phases once per decision.

**Check it's a design decision.** This skill covers choices about the experience itself: user experience direction, the product's shape, UI and interaction choices, content and layout calls, and the user or business reasoning behind them. It does not cover operational decisions — staffing, process, tooling, roadmap order, or who owns what. Those have different sources and different sensitivity, and packaging the debate around them for a stakeholder can do harm. If the named decision is operational, say so plainly and offer to help as a regular research request instead, outside this skill.

If the user can't name a decision cold, offer to scan the sources they have (a Figma file's comments, a project channel, recent crit notes) and list the design decisions visible there, so they can pick one. Then run the phases on the pick.

**Who the writeup is for.** A PM catching up, an exec reviewing scope, an engineer inheriting the work. This shapes how much design vocabulary to use and how much project context to spell out. If the user doesn't say, assume a product stakeholder who knows the project but missed the discussion, and note that assumption when you deliver.

Then collect the sources. The user points, you dig. Accept in any combination:

- **Figma file or comment link** — read the comment threads, not the canvas
- **Slack thread or channel link** — read the thread and enough surrounding channel context to catch spillover
- **Meeting notes or transcript** — Google Doc URL, file path, or pasted text
- **Anything else** — a PRD section, an email, a Jira comment; read what you're given

Don't ask the user to inventory every source upfront. Take what they have and move.

---

## Phase 2: Read

Read each source fully before synthesizing anything.

**Start with explicit decision logs.** AI meeting-notes docs (Gemini notes and similar) often contain a literal "Decisions" or "Aligned" section that names the call in one line. Find those first; they anchor everything else you read. The surrounding summary sections and the raw transcript then supply the reasoning and the debate.

**Expect long transcripts.** Full meeting transcripts routinely exceed what a document tool returns in one call. When a read overflows to a saved file, extract the relevant sections from that file (the notes summary, the decision log, and the presenter's window in the transcript) rather than giving up on the source or re-fetching it whole.

You are looking for the anatomy of the decision:

- **Options on the table** — every alternative that was named, sketched, or argued for, even briefly
- **Reasons given** — arguments for and against each option, and who made them
- **Evidence cited** — user research, data, a design system constraint, an engineering cost, a precedent from another product
- **The turn** — the moment the group converged, or the person who made the call. Note where and when it happened.
- **Tradeoffs acknowledged** — what people said they were giving up by choosing this
- **Conditions and open threads** — "let's revisit if metrics dip," "this assumes the API ships," anything the decision was contingent on

Keep track of where each piece came from. Every claim in the final writeup should be traceable to a source.

Watch for signal that changes the story:

- The decision itself may change shape as you read. A question framed as "why did we pick A over B" often turns out to be "why did A and B become one thing with a rule between them." When the sources reveal a different framing than the user gave you, restate the decision in its corrected form, tell the user what shifted, and build the writeup around the real shape rather than forcing the original framing.
- The stated reason and the real reason can differ. If the thread says "cleaner UX" but the deciding message was "we can't build the other one by the deadline," the writeup should carry the real one.
- Decisions often happen in the gaps. A Figma thread that goes quiet and a design that changed anyway usually means the call happened somewhere else — in a meeting, a DM, a hallway. Name that gap rather than papering over it.
- Dissent matters. If someone disagreed and was overruled, that belongs in the writeup, framed neutrally. Stakeholders trust a rationale more when it shows the debate.

---

## Phase 3: Fill gaps

After reading the handed-over sources, take stock. Can you answer, with evidence: what was decided, what the alternatives were, why this one won, and what was traded away?

For whatever is missing, run **one bounded search pass**:

- Glean search on the decision's key terms (feature name, the competing options, the project name), scoped to a date range around when the decision happened
- If a Slack channel was shared, scan a wider date window in that channel for related threads
- If a Figma file was shared, check for comment threads on adjacent frames

Read anything promising, then stop. This is one pass, not an investigation. If the search comes up empty, the gap goes in the writeup as a gap.

Never fill a gap with a plausible-sounding reason. A rationale writeup that invents rationale is worse than no writeup: the stakeholder will repeat it, and now the team's official history is fiction. "The sources show the team converged on tabs, but the reasoning wasn't captured in writing" is a legitimate finding. Deliver it as one.

---

## Phase 4: Package

Write the writeup in chat. Shape it to fit the decision rather than forcing every section, but the full anatomy looks like:

**The decision.** One or two sentences: what was chosen, roughly when, and by whom if that's clear.

**What was on the table.** The alternatives, each described in a sentence, neutrally. The rejected options deserve a fair account of what made them attractive.

**Why this one won.** The reasons, in order of how much they actually drove the call. Attribute where it helps ("engineering flagged that...", "the research from March showed..."). Lead with the reason, then the attribution.

**What it cost.** The tradeoffs the team accepted, in plain terms.

**Open threads.** Conditions, revisit triggers, and dissent that didn't win but shouldn't be forgotten.

**Where this comes from.** A short list of the sources read, with links where they exist, so the stakeholder can go deeper. Flag any gaps here too: "the final call happened in a meeting we don't have notes for."

After the writeup, add one line offering the obvious next steps — trimming it for a specific audience, or reshaping it for a doc or deck — but leave the sending and pasting to the user.

---

## Voice

The writeup is for a stakeholder, so it reads like a person explaining a call to a colleague, not like a report generated from a transcript.

- Write in sentences and short paragraphs. Bullets only where the content is genuinely a list.
- No em-dashes. No "on the one hand, on the other." No slogans or wrap-up flourishes.
- Say "the team" or name people; never "it was decided."
- Keep design jargon to what the stated audience will know. Spell out anything they won't.
- Confidence should match evidence. State what the sources show plainly; mark what you inferred as inference ("the timing suggests..."); label gaps as gaps.

---

## Limitations to surface

- **Written record bias.** The sources capture what was typed, not what was said. If the trail is thin, the decision probably happened out of band; say so rather than overreading the fragments that exist.
- **Figma comment access.** Reading comments requires access to the file, and resolved comment threads can hide the best material. If a file won't open or looks sparse, ask the user whether resolved threads held the discussion.
- **Slack search depth.** Old threads and private channels may be unreachable. Note when a search window came back suspiciously empty.
- **One decision per run.** Braided decisions ("tabs vs. accordion" tangled up with "settings page vs. modal") produce muddy writeups. If the sources reveal two decisions, tell the user and offer to package them separately.
