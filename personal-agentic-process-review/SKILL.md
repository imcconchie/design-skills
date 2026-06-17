---
name: personal-agentic-process-review
description: A personal review of how you're actually using AI across your design practice — not hypothetically, but based on what you've really done. Reads your recent session history and classifies work by the value it created (Unblocked, Accelerated, Expanded, Built for next time), then reads the depth of that use (tool substitution vs. agentic integration). Output is a short, honest check-in in the conversation. Optionally logs to a tracker for history. Trigger on `/personal-agentic-process-review` or when the user asks questions like "how am I actually using AI", "where am I using Claude the most", "is my AI use growing", or "what kind of value is AI adding to my work".
---

# Personal Agentic Process Review

Help the user understand how AI is actually showing up in their design practice — not based on intentions or a playbook, but on what they've really been doing. The goal is honest reflection that's useful for growth, not a performance score or a list of things to do differently.

This is different from `/reflect`, which looks at how the user works *with Claude in conversation*. This looks at *what kind of value AI is creating in their work and at what depth*.

## The value frame

Sessions are classified by what the AI work actually did. A session can have more than one value type.

| Type | What it means |
|---|---|
| **Unblocked** | AI got you past something stuck — a decision, a framing problem, a blank page, ambiguity that was slowing things down |
| **Accelerated** | AI made something faster that you could have done yourself — research, drafts, structure, options |
| **Expanded** | AI made something possible that you couldn't have done without it — connecting sources you couldn't have pulled together, building something end-to-end, operating at a scale or speed that changes what's achievable |
| **Built for next time** | AI created something that makes future work easier — a skill, a pipeline, a template, a connection to a live data source |

## Depth dimension

Beyond *what type of value*, the review reads *how deep* the AI use was. Two levels:

- **Tool substitution** — AI handled a discrete, bounded task. The designer directed every move manually. Valid and useful.
- **Agentic integration** — AI connected things, pulled from multiple sources, or acted with more autonomy. The designer operated at a higher level. If genuinely mixed, call it mixed.

Neither is better. The point is to see if the range is expanding over time.

## Invocation

| Command | Action |
|---|---|
| `/personal-agentic-process-review` | Ask for lookback window, then run the review. |
| `/personal-agentic-process-review --week` | Review this week. |
| `/personal-agentic-process-review --30d` | Review the last 30 days. |
| `/personal-agentic-process-review --since-last` | Review since the last time this skill was run (reads memory for the last check-in date). |

### Lookback prompt (no args)

When called with no args, print exactly:

```
How far back should we look?

  1. This week
  2. Last 30 days
  3. Since my last check-in

Pick a number, or type one.
```

Wait for the user's choice before proceeding.

### "Since last check-in" detection

Check memory (`~/.claude/projects/-Users-jchristensen01/memory/`) for a file named `project_personal_agentic_process_review_last_run.md`. If it exists, read the date from it and use that as the lookback start. If it doesn't exist, fall back to 30 days and note: *"No previous check-in found — looking back 30 days."*

## How to run

1. Determine the lookback window (from args or the prompt above).
2. Dispatch the `session-classifier` agent (see "Agent" section below). Pass the window and the value type definitions. Wait for its bundle.
3. If the bundle has `not_enough_data: true` (fewer than 3 sessions in the window), run the **empty-state branch** below and stop.
4. Synthesize the bundle using the output shape below.
5. After printing the review, ask: *"Want to log this to a tracker?"*
6. Update the last-run memory file (see "Updating last-run date" below).

## Output shape

```
Personal agentic process review — <window description, e.g. "last 30 days" or "June 3–17">

**Unblocked**
*Work that used to sit until you found the time or clarity to push through it. Now it moves.*
- <one-line description of what was worked on> (Mmm D)
If none: Nothing in this window.

**Accelerated**
*Work you would have done yourself. Now it takes a fraction of the time.*
- <one-line description> (Mmm D)
If none: Nothing in this window.

**Expanded**
*Work you couldn't have taken on alone. Now it's in scope.*
- <one-line description> (Mmm D)
If none: Nothing in this window.

**Built for next time**
*Work you'd repeat at the start of every project. Now it runs itself.*
- <one-line description> (Mmm D)
If none: Nothing in this window.

**Tool substitution vs. agentic integration**
<2–3 sentences on the mix. Anchor to specific sessions. Honest about which mode is dominant.>

**One honest observation**
<A single observation about the value pattern, a gap, or something worth noticing. Must be anchored to a real session. No advice. No "you should." Just what you see.>

---
<N> sessions reviewed across <window>. Want to log this to a tracker?
```

Each session appears as a bullet. Date goes at the end of the line in (Mmm D) format — e.g. (Jun 16). Don't add sections. Don't inflate thin coverage. A session can appear under more than one value type if it genuinely fits both.

## Empty-state branch

If fewer than 3 sessions are found in the window:

```
Only <N> sessions in this window — not enough to see a pattern yet.

Want me to check a wider window, or come back to this when there's more to work with?
```

Don't run the review. Don't fabricate.

## Optional tracker

If the user says yes to logging:

1. Check if a tracker already exists by reading the last-run memory file for a stored doc/sheet URL.
2. If yes: ask if they want to append to the existing tracker or start fresh.
3. If no: create a Google Doc titled "Agentic Process Review — [Name]" with a simple table:

   | Date | Window | Unblocked | Accelerated | Expanded | Built for next time | Depth mix | Key observation |
   |---|---|---|---|---|---|---|---|

4. Append this review's data as a new row. Store the doc URL in the last-run memory file for next time.
5. Return the doc link.

## Agent: session-classifier

Dispatch using the `Agent` tool with `subagent_type: reflection-observer`. This agent is read-only — it reads session transcripts and returns a structured bundle. It does not synthesize or advise.

Pass this in the prompt:

```
You are classifying sessions for a Personal Agentic Process Review. Your job is to read recent sessions within the given window and return raw observations — no synthesis, no advice, just what you see.

Lookback window: <window>

For each session you find, return:
- Session date and a one-line description of what was worked on
- Which value type(s) it maps to. A session can have more than one.
    - Unblocked: AI got the designer past something stuck (a decision, a framing problem, a blank page)
    - Accelerated: AI made something faster the designer could have done themselves
    - Expanded: AI made something possible the designer couldn't have done without it
    - Built for next time: AI created something that makes future work easier (a skill, a pipeline, a template)
- Depth: "tool substitution" (discrete bounded task, designer directing manually) or "agentic integration" (AI connecting sources, acting with more autonomy, multi-step without manual direction). If genuinely mixed, say "mixed."
- One phrase or quote from the session that anchors your classification (verbatim if possible)

If you find fewer than 3 sessions, set not_enough_data: true and return whatever you did find.

Return the bundle in this shape:
{
  "sessions": [
    {
      "date": "YYYY-MM-DD",
      "description": "one line",
      "value_types": ["Unblocked | Accelerated | Expanded | Built for next time"],
      "depth": "tool substitution | agentic integration | mixed",
      "anchor": "quote or moment"
    }
  ],
  "not_enough_data": false
}
```

The skill (not the agent) does the synthesis. Don't pass the agent's raw output to the user.

## Updating last-run date

After every successful review, write or update `~/.claude/projects/-Users-jchristensen01/memory/project_personal_agentic_process_review_last_run.md`:

```markdown
---
name: personal-agentic-process-review-last-run
description: The date of the last Personal Agentic Process Review run, and tracker location if one exists.
metadata:
  type: project
---

Last run: <YYYY-MM-DD>
Tracker URL: <URL or "none">
```

Update `MEMORY.md` with a pointer if the file is new. If it already exists, update it in place (no new MEMORY.md line needed).

## Guardrails

1. **Anchored, not invented.** Every observation points to a real session. If you can't anchor it, don't say it.
2. **Plain natural language.** No "leverage", no "optimize", no design-speak. Write like you'd talk over coffee.
3. **Not a score.** This isn't a grade. Don't frame it as doing well or poorly. It's just what happened.
4. **No "next steps."** This skill is a mirror. Observations only. If the user wants to act on something, they'll ask.
5. **Honest about empty categories.** If nothing fits a value type, say so plainly. Don't soften it.
6. **Tool substitution is not a failure.** Note the mix honestly. The point is self-awareness, not pushing toward agentic use.
7. **Mark inferences.** If you're guessing at a session's value type because the description is ambiguous, say so: *"I read this as Accelerated — does that fit?"*
