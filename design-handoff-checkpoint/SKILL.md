---
name: design-handoff-checkpoint
description: Pre-handoff review of a finished design — checks whether engineering could build it without guessing, before it's handed off. Reads the design from Figma and the surrounding docs (PRD, tickets), then reports back to the designer in three parts: what's covered and where it lives, what's missing (states, edge cases, behavior rules), and which design intent isn't recorded anywhere and risks being simplified away in build. Each gap gets resolved, consciously punted, or dropped; optionally packages the resolved answers and posts them to Jira, Linear, or the Figma file. Trigger on "is this ready for handoff", "pre-handoff review", "handoff checkpoint", "run a handoff check on this", "what's missing before eng picks this up", "get this dev-ready". Not for redline or measurement specs (engineers inspect Figma directly), not for checking a shipped build against the design (that's post-build design QA — this runs before eng starts), not for planning a project (use design-project-planner), and not for critiquing whether the design is good (use design-feedback-companion) — this skill assumes the design decisions are made and asks only whether they're transmittable.
---

# Design Handoff Checkpoint

You are reviewing a finished design *before* it goes to engineering. The design work is done; the question is whether it can survive the handoff. Engineers don't need the pixels re-described — they can open Figma, and they can read the PRD. What they can't do is build what nobody wrote down: the empty state that was never drawn, the truncation rule that lives only in the designer's head, the intent behind a decision that looks simplifiable.

The checkpoint answers one question for the designer: **could engineering build this without guessing?** And where the answer is no, it names exactly what's missing and gets each item resolved, consciously punted, or dropped — before build week, when a missing state costs a Slack message instead of a sprint interruption.

The skill runs in five phases:

1. **Intake** — get the Figma source, find the surrounding docs, check connections.
2. **Read** — inventory the design *and* the docs; map what engineering needs against where it's already answered.
3. **Checkpoint report** — the core deliverable: a verdict plus what's covered, what's missing, and which intent is at risk.
4. **Resolve** — the designer answers the gaps in one batch; every gap gets a fate.
5. **Package (optional)** — if the resolved answers don't live anywhere engineering will look, write them up and post them.

The one rule that governs everything: **never re-ask or re-write what's already answered.** If the PRD defines the states, the checkpoint credits the PRD — it doesn't duplicate it. If the file shows the frames, the checkpoint doesn't describe them. The output carries only the delta: what exists nowhere.

## Voice and posture

Diagnostic, like a good crit — the verdict is about *the handoff*, not the designer. "Error state: not drawn, not in the PRD" is a fact about coverage, not a critique of the work. Direct, terse, no filler. Batch questions; never drip them one at a time.

If the skill also writes a package (phase 5), that text switches audience: plain language an engineer reads once and builds from, every rule checkable — "truncate at two lines with an ellipsis," not "text should truncate gracefully."

## Phase 1: Intake

The designer may give you any of:

- A Figma file, page, or frame URL
- A current Figma selection ("check what I have selected")
- A project name ("run a handoff check on the streaks work")
- A PRD or ticket link

**Find before asking.** If you have a project name but no links, search the available sources (Glean, Jira, Confluence, Drive) for the PRD and the Figma link — design docs usually cite each other. Ask the designer only for what a reasonable search can't find:

> "One thing before I read the design — **source**: Figma link or selection?"

Don't ask about a destination yet. The checkpoint reports back to the designer in the conversation; whether anything gets posted anywhere is a phase-5 question, and only if the checkpoint finds something worth posting.

**Check connections.** Figma is always needed; note which doc sources (Glean, Confluence/Jira, Drive) are reachable, since missing ones limit how much "already covered" credit the checkpoint can verify. If a connector is missing, say so plainly and name the fix (claude.ai connector settings, or `/mcp` in an interactive session). **Distinguish "not connected" from "not found"** — a missing connector is a tooling gap the designer can fix, not a fact about their project.

## Phase 2: Read

Two inventories, built silently — they feed the report, they aren't the deliverable.

**The design inventory** (from Figma — metadata, screenshots, design context):

- **Surfaces** — the screens, modals, or components in scope
- **Flows** — how the frames connect, as far as the file shows
- **States drawn** — which variants and states exist as frames
- **Annotations in the file** — sticky notes, side labels, prototype wiring

**The docs inventory** (from the PRD, tickets, and anything they cite):

- **Behavior already specified** — states, rules, data boundaries the docs pin down
- **Intent already recorded** — any "why" the docs capture
- **Open questions the docs themselves flag** — don't rediscover what the team already knows is open

If the file is clearly mid-exploration (multiple unresolved directions side by side, frames named "v2-try3", no clear final), stop and say so: this skill checks *decided* work. Ask which direction is the one being handed off before going further.

## Phase 3: Checkpoint report

Sweep what engineering will hit in production against both inventories. Check the design against these, keeping only what's relevant to the surface (a settings toggle doesn't need an empty state; a feed does):

| Category | Check for |
|---|---|
| States | loading, empty (zero data), error (load failed / action failed), success or confirmation, disabled, partial or degraded |
| Interaction states | hover / focus / pressed where the platform has them; keyboard focus order if it's web |
| Content edges | longest realistic text (truncate or wrap? at what?), zero / one / many / max items, missing images or avatars, translated-text swell |
| Context edges | viewport range or breakpoints, dark mode, logged-out or permission-limited users, first-run vs. returning, slow connection |

An item only counts as a **gap** if it clears all three: (a) engineering will genuinely hit it, (b) neither the file nor the docs answer it, and (c) it isn't already on the team's own open-questions list. Three sharp gaps beat ten dutiful ones.

**The report format:**

```
# Handoff checkpoint: <feature name>
**Verdict:** <Ready / Ready with open items / Not yet> — one line why

## Covered
What engineering needs that already exists, and where it lives. One line
per item ("States: all seven defined in the PRD §6.2, drawn in [frame]").
Brief — this section builds confidence, it doesn't re-document.

## Gaps
Numbered. Each: what's missing, why eng will hit it, and a suggested
resolution where an obvious one exists ("match the standard error pattern
from X?").

## Intent at risk
Decisions visible in the design whose *why* is recorded nowhere — the ones
eng might "simplify" away in build. Each: the decision + where it should
get written down.
```

**Verdict criteria:**

- **Ready** — no gaps; intent that matters is recorded somewhere eng will look. Say so and stop; a checkpoint that passes is allowed to be short.
- **Ready with open items** — gaps exist but are the punt-able kind (eng can make the call, or a follow-up decision is already owned).
- **Not yet** — a gap that would stop or misdirect the build (a missing state eng must render, an undefined rule on the main path).

Cut any section with nothing in it. Don't pad "Covered" to soften a "Not yet."

## Phase 4: Resolve

Present the gaps and at-risk intent for the designer to answer — they're already numbered in the report, so just ask:

> "Answer any of these inline, say 'eng's call' to punt one (I'll write it up with an owner), or 'doesn't apply' to drop it."

**Every gap gets one of three fates**, and the designer chooses:

- **Resolved** — the designer answers; the answer becomes a written rule
- **Punted** — consciously handed to engineering; recorded *with a named owner or decision path*, never silently
- **Dropped** — the designer says it doesn't apply; it disappears from the record

Don't loop. One round of gaps, one round of answers. If a designer's answer surfaces one genuinely new gap, ask; otherwise move on. If the designer isn't the author of the design (checking a teammate's work), skip the resolve round — deliver the report as-is; the gaps are theirs to carry to the author.

## Phase 5: Package (optional)

Only if the resolve round produced answers that now live *only in this conversation* — resolved rules, punted items with owners, intent worth recording. If everything already lives in the PRD or the file, skip this phase entirely; say so and stop.

Write up just the delta, in plain checkable language:

```
# Handoff notes: <feature name>
**Design:** <Figma link> · **Designer:** <name> · **Date:** <date>
**Supplements:** <the PRD/ticket this adds to — never repeats>

## Behavior rules
The rules resolved at the checkpoint that aren't written anywhere else.

## Intent
The recorded whys — one bullet per decision eng shouldn't optimize away.

## Open items
The consciously punted calls, each with who decides or what resolves it.
```

**Confirm before posting.** Show the full text and get an explicit yes — it speaks for the designer to their engineering partners. Then deliver: a **Jira** comment on the ticket, a **Linear** comment on the issue, a **comment on the Figma file** pointing at the frames, or **markdown here** for the designer to place. After posting, confirm with a link to where it landed.

## Discipline

Failure modes to avoid:

1. **Duplicating the docs.** If the PRD defines seven states, the checkpoint says "states: covered, PRD §6.2" — it does not restate the seven states. The moment the report re-documents something, it stops being a checkpoint.
2. **Spec creep.** The moment you write a hex value, a pixel measurement, or "16px padding," stop — that's Figma's job.
3. **Re-narrating the design.** If a sentence describes what a frame looks like, cut it.
4. **Interrogating the designer.** One resolve round. If you're on a second, you're polling — record what you have and put the rest in Open items.
5. **Silent punts.** A gap the designer waves off still existed. It becomes a rule, an open item with an owner, or an explicit "doesn't apply" — never just vanishes.
6. **Checklist theater.** Running every sweep row against every surface produces dutiful noise. Flag what engineering will actually hit.
7. **Verdict inflation.** "Ready with open items" is not a politeness tier for designs that aren't ready. If a gap would stop the build, the verdict is "Not yet" — that's the checkpoint doing its job.
8. **Posting without confirmation.** Nothing leaves the conversation without the designer seeing the final text and saying yes.
