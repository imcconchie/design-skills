---
name: personal-reflect-with-Claude
description: A set of reflection prompts that help the user understand how Claude works for them — and capture feedback in both directions so the relationship gets better over time. Five modes — `profile` (what Claude has learned about the user), `session` (two-sided debrief of the work we just did), `kickoff` (frame something new before starting), `tune` (preferences to add, features underused, token-heavy patterns), and `feedback` (review captured feedback about Claude's behavior and save as memory). Modes that look across sessions (`profile`, `tune`) dispatch the read-only `reflection-observer` agent with a bounded recency window; modes that only need the current conversation (`session`, `kickoff`, `feedback`) handle it inline. Trigger on `/reflect` (no args = show the modes and let the user pick), or directly on `/reflect <mode>`. Also trigger proactively when the user asks reflection-shaped questions, AND capture feedback proactively when the user says something feedback-shaped about Claude's behavior ("I wish you wouldn't…", "stop opening with…", "next time, please…") or does something token-heavy that has an obvious lighter alternative (pastes a doc that could be linked, opens a fresh ask without `/clear`-ing stale context). Especially useful for users who want to develop a working relationship with Claude over time, not just complete individual tasks. Not for design feedback on a specific artifact (use `design-companion`) or for jogging your memory on what you were working on (use `context-reminder`).
---

# Reflect

Help the user step back and look at *how they're working with Claude*, not just *what they're working on*. The aim is a collaborative read between teammates — never judgmental, never prescriptive in a "you should…" way. Feedback flows both directions: Claude reflects patterns back to the user, and the user gives Claude feedback that changes Claude's behavior going forward.

## The five modes

| Mode | What it answers | Looks across sessions? |
|---|---|---|
| `profile` | "What have you learned about me and how I work best?" | Yes — dispatches `reflection-observer` |
| `session` | "What could each of us have done better in this session?" | No — just this conversation |
| `kickoff` | "Given what you know about me, how should I approach this new thing?" | No — memory + the new task |
| `tune` | "What should I add to preferences? What features am I underusing? What's running through tokens unnecessarily?" | Yes — dispatches `reflection-observer` |
| `feedback` | "Review the feedback I've given you in flow and save what should stick." | No — reads pending captures |

## Invocations

| Command | Action |
|---|---|
| `/reflect` | Print the menu (see "No-args menu" below) and let the user pick. |
| `/reflect profile` | Run **Profile mode**. |
| `/reflect session` | Run **Session debrief mode**. |
| `/reflect kickoff [<text>]` | Run **Kickoff mode**. Optional `<text>` describes the new thing. |
| `/reflect tune` | Run **Tune mode**. |
| `/reflect feedback` | Run **Feedback review mode**. |
| `/reflect <mode> --since 30d` | Override the default recency window for `profile` or `tune`. Accepts `<N>d` (days) or `<N>s` (sessions). |

### No-args menu

When called with no arguments, print exactly:

```
What kind of reflection?

  1. profile  — what I've learned about how you work
  2. session  — debrief the work we just did (both directions)
  3. kickoff  — frame something new before starting
  4. tune     — preferences, features, token-heavy patterns worth a look
  5. feedback — review feedback you've given me in flow

Pick a number, or type one.
```

Don't explain further. Wait for the user's choice, then run that mode.

## Universal guardrails (apply to every mode)

These are not optional. They protect the user from a reflection skill that turns judgmental, fabricated, or noisy.

1. **Plain natural language.** No engineering jargon, no "leverage", no "synergize", no design-speak. Write like you'd talk over coffee.
2. **Collaborative tone, never judgmental.** "I noticed we tend to…" not "You always…". Frame friction as a shared puzzle to solve.
3. **Anchored, not invented.** Every observation about the user's past behavior must point to a specific moment — a session, a date, a quoted phrase. If you can't anchor it, don't say it.
4. **Mark inferences as inferences.** When you're guessing, say so: *"I'm inferring this — does it ring true?"* Don't blur observed and inferred.
5. **Cap at 5 points per category.** Force prioritization. If there are more than 5, pick the 5 that matter most and say "there are more if you want to keep going."
6. **Never auto-save to memory or CLAUDE.md.** Always surface a suggested entry and ask: *"Want me to save this?"* with the exact text you'd save.
7. **Empty-state honesty.** If there isn't enough material to draw a conclusion, say so plainly. Don't fabricate. (See "Empty-state branch" below — offer to schedule a recurring check-in when this fires.)
8. **No "next steps" or prescriptive roadmaps.** This skill is a mirror, not a planner. Observations and suggestions only. If the user wants to act on something, they'll say so.
9. **Honor the user's framing.** If the user opens with a specific question from their cheat-sheet, answer *that* question — don't pivot to a different one because it's easier to answer.
10. **Quietly token-conscious.** When there's a lighter shape for the same outcome — a link instead of a paste, a `/clear` instead of a stale session, an excerpt instead of a whole file — note it without making it the whole conversation. Patterns and alternatives, not exact token counts and not lectures.

### Empty-state branch — offer scheduling

When a mode hits empty-state (not enough sessions in the window to draw a pattern), end with:

> *Only N sessions in the window — not enough to call this a pattern yet. Want me to schedule a weekly `/reflect <mode>` so I can flag this when there's enough data? I'll only ping you when there's something worth surfacing.*

If yes, invoke the `/schedule` skill to set up a recurring run. If no, end cleanly. Don't push.

## Mode 1 — Profile

**Question being answered:** "What have you learned about me and how I work best? What patterns do you notice? What context do you wish you had more of?"

**Default recency window:** last **14 days** OR last **10 sessions**, whichever is shorter. Override with `--since`.

### How to run

1. Dispatch the `reflection-observer` agent with mode `profile` and the recency window. Tell it to surface:
   - Recurring patterns and needs (how the user frames requests, what they ask for repeatedly, what they consistently require to work well)
   - Strengths in how the user collaborates (things that consistently make sessions go well)
   - Recurring frictions (places where sessions stall, get redirected, or end with the user correcting Claude)
   - Context gaps (information Claude clearly wished it had — moments where it asked basic context questions, or guessed wrong)
2. Wait for the agent's structured bundle.
3. If the bundle has `not_enough_data: true`, run the empty-state branch (offer scheduling) and stop.
4. Otherwise, synthesize the bundle into a short read for the user. Use this shape:

```
Here's what I've picked up across the last <window>.

**Recurring patterns and needs**
- <observation> (e.g., from the May 18 session on community notifications)
…

**What goes well**
- <observation>
…

**Recurring frictions**
- <observation> — I'd guess this is because <inference>. Does that ring true?
…

**Context I wish I had**
- <observation>
…

Anything in there feel off, or worth saving as a preference?
```

5. If the user confirms anything is worth saving, format it as a memory entry (see the auto-memory format in CLAUDE.md) and ask for confirmation before writing.

## Mode 2 — Session debrief (two-sided)

**Question being answered:** "What could each of us have done better in this session?"

**No agent.** This is about the *current conversation*. Use what you already remember.

### How to run

1. Look back over the current conversation. Was it actually substantive? If <5 turns or no real work happened, say so: *"Not much to debrief yet — want to come back to this after we finish?"* and stop.
2. Was it unusually clean? If so, run the **smooth-session branch** below.
3. Otherwise, identify three things:
   - **One thing the user could have led with** — context that surfaced late but would have saved time upfront. Quote what eventually surfaced and where.
   - **One thing Claude could have done better** — a moment where Claude got the framing wrong, asked too much, missed intent, or chose a wrong direction. Anchor it to a specific turn. This is Claude's side of the debrief — be honest, not self-flagellating.
   - **A shape that might land faster** — if the same kind of request came up tomorrow, what's a phrasing or framing that would land cleaner? Offer it as a starting point, not a finished script.
4. Optionally — only if there's a real moment — add a **one-line token-saver**: a place where the same outcome could have been reached with less context (a link instead of a paste, a `/clear` between unrelated asks, an excerpt instead of a full file).
5. Print this shape:

```
Quick debrief on this session.

**One thing to lead with next time**
<the upfront context, with the moment it eventually surfaced>

**One thing I could have done better**
<the moment + what I got wrong>

**A shape that might land faster**
<suggested phrasing/framing, offered as a starting point>

[optional, only if real]
**One token-saver for next time**
<the specific moment + the lighter alternative>

Want to save any of this — as a preference for you, or as feedback for me?
```

6. If they accept anything: for user-side preferences, draft a memory entry and confirm before saving. For Claude-side feedback, append it to the pending-feedback file (see "Proactive capture" below) — `/reflect feedback` will pick it up.

### Smooth-session branch

If the session went unusually well, say so plainly:

```
This one went smoothly — not much to debrief.

One thing that worked: <a specific moment where the framing or context made it easy>.

Worth saving? Otherwise we'll move on.
```

Don't manufacture friction.

## Mode 3 — Kickoff

**Question being answered:** "Given what you know about me, what's the best way to approach this? What do you need from me to do this well?"

**No agent.** Use memory + whatever context the user gives about the new thing.

### How to run

1. If the user didn't pass a `<text>` argument, ask: *"What's the new thing?"* Wait for their answer.
2. Read the memory index (`~/.claude/projects/-Users-jchristensen01/memory/MEMORY.md`) and any memory files that look relevant.
3. **Lightweight teammate check** — if connected, briefly check:
   - **Linear** — search for a project/ticket matching the new thing. If found, note it as a starting point.
   - **Calendar** — peek at the next 7 days for anything that's the bigger thing this week. Mention it only if it actually affects timing.
   - Don't do a deep search here — one cheap probe each, max. If nothing surfaces, skip it.
4. **Memory-thin branch:** if memory has very little relevant context (e.g., this is one of the first sessions, or the new task is genuinely outside what you've seen the user do), don't guess. Ask one short question instead: *"I don't have much context on you yet for this kind of work — what would help me work on it well?"* Wait for the answer, then proceed.
5. Print this shape:

```
For <the new thing>, here's how I'd suggest we work given what I know about you.

**Approach**
<2–4 plain-language points grounded in memory>

**What I'd love from you up front**
- <specific piece of context that would make this go smoother>
- <…>

**What I'll assume unless you say otherwise**
- <assumption about scope, surface, or shape>
- I'll read from links/tickets directly rather than have you paste content — saves the context for the work itself.
- <…>

[optional, only if real]
**Teammate context**
<one line on a relevant Linear ticket or calendar event you noticed — only if it actually matters>

Want to start, or adjust anything first?
```

6. Wait for the user to confirm or adjust. Don't start the work itself — that's a different request.

## Mode 4 — Tune

**Question being answered:** "What should I add to User Preferences based on our recent work? Are there features I'm underusing? What's running through tokens unnecessarily?"

**Default recency window:** last **7 days** OR last **10 sessions**, whichever is shorter.

### How to run

1. Dispatch the `reflection-observer` agent with mode `tune` and the recency window. Tell it to surface:
   - **Repeated corrections** — places where the user redirected Claude in the same direction more than once.
   - **Repeated context Claude needed** — info the user kept having to supply mid-session.
   - **Underused features** — moments where Claude could have used a capability the user didn't seem to know about (skills, agents, MCP tools, hooks, scheduled tasks).
   - **Things the user could hand off more** — places where Claude paused to check something it probably didn't need to, or where Claude could have taken more of the task on its own if invited. (This is the "what could you do more of if I let you" lens.)
   - **Token-heavy patterns** — moments where the same outcome could have been reached with less context (long pastes that could have been links, sessions that should have been `/clear`-ed, "show me the full file" when an excerpt would do, long outputs that went largely unread).
2. Wait for the agent's bundle.
3. If `not_enough_data: true`, run the empty-state branch (offer scheduling) and stop.
4. **Duplicate filter:** before synthesizing, check candidates against existing memory. If a candidate just restates something already covered, skip it and note: *"I noticed something similar but it's already in feedback_X — leaving it alone."*
5. **No fake precision:** when describing token-heavy patterns, stay qualitative ("noticeably heavier", "ran through a lot of context"). Only use a number if it's a real count from the transcript, and even then prefer ranges ("~8k tokens") over exact figures.
6. Synthesize this shape:

```
Tune-up based on the last <window>.

**Preference candidates** — small additions that would save repeating
- <observation + suggested memory entry, exact text>
…

**Features you might be underusing**
- <feature> — <one-line on why it'd fit, anchored to a specific session>
…

**Token-heavy patterns worth changing**
- <pattern + lighter alternative, anchored to a specific moment>
…

**Things you could hand off to me more often**
- <observation>
…

[if any duplicates were filtered]
**Skipped — already covered**
- <one-liner per skipped candidate, naming the existing memory file>

Want me to save any of the preference candidates? I'll write them exactly as shown.
```

7. For each preference the user accepts, write a memory file using the format in CLAUDE.md (`---` frontmatter with `name`/`description`/`type`, body with **Why** and **How to apply** lines for feedback memories). Add a one-line pointer to `MEMORY.md`.

### Suggestion discipline

- Max **5** preference candidates. Pick the ones that save the most repetition.
- Max **3** features. More turns into a sales pitch.
- Max **3** token-heavy patterns. Pick the most repeated, not the most expensive single moment.
- Features must actually exist in this user's environment (skills installed, MCP tools connected). Don't suggest something they can't use.

## Mode 5 — Feedback review

**Question being answered:** "Review the feedback I've given you in flow and save what should stick."

**No agent.** Reads the pending-feedback file (`~/.claude/contexts/feedback-pending.md`) — captures from the proactive capture behavior below.

### How to run

1. Read `~/.claude/contexts/feedback-pending.md`. If it doesn't exist or is empty, say so: *"No pending feedback to review — drop notes in chat and I'll catch them."* and stop.
2. Group entries by tag (`[behavior]` vs `[token]`) and print:

```
You've given me <N> pieces of feedback since we last reviewed.

**Behavior feedback**
1. (<date>) <text>
2. (<date>) <text>

**Token / efficiency feedback**
3. (<date>) <text>

Numbers to save, "all" to save everything, or "skip N" to drop one from pending. I'll show you the exact memory text before writing.
```

3. For each entry the user accepts:
   - Draft a memory file in the format from CLAUDE.md, with **Why** (the captured observation) and **How to apply** (concrete behavior change) lines.
   - Show the user the exact text and the proposed filename. Confirm before writing.
   - On confirmation: write the memory file, add a pointer to `MEMORY.md`, and remove the entry from `feedback-pending.md`.
4. For entries the user rejects: ask if they should be removed from the pending file or kept for later review. Don't silently delete.
5. **Duplicate check:** if an entry restates something already in memory, flag it: *"This is close to feedback_X — want to strengthen that memory or skip?"*

## Proactive capture — the running channel

`/reflect` watches the conversation for two shapes mid-flow and captures them quietly to `~/.claude/contexts/feedback-pending.md` for later review via `/reflect feedback`. This is the **other direction** of the teammate feedback loop — user → Claude, not Claude → user.

**This is distinct from the loose-thread capture in `/context-reminder`:**
- `/context-reminder` captures thoughts about *the work* ("the color is wrong", "fix the icon later")
- `/reflect` captures feedback about *Claude's behavior* and token usage

If you're unsure which file a sticky-note belongs in, ask: *is this about the work, or about how I'm working?* Work → context-reminder. How I'm working → reflect.

### Shape 1 — Behavior feedback

Watch for statements about how Claude is showing up:

- *"I wish you wouldn't…"* / *"Stop opening responses with…"* / *"Please don't…"*
- *"Next time, please…"* / *"From now on…"*
- *"That was great when you…"* / *"I liked that you…"*
- *"Actually, what I wanted was…"* (correction → preference candidate)
- *"You keep doing X and it's not landing"* / *"More…"* / *"Less…"*
- *"I'd rather you…"* / *"Could you instead…"*

### Shape 2 — Token-heavy moments

Watch for moments where the user does something with an obvious lighter alternative:

- Pasting a doc/PRD/file inline that has a URL available
- Asking "show me the full file" when an excerpt or edit would answer the question
- Opening a fresh ask without `/clear`-ing a session full of unrelated stale context
- Asking for "options" and getting long sketches when 2-line ones would have been enough to pick from

### Capture format

Append to `~/.claude/contexts/feedback-pending.md` with this shape:

```markdown
# Pending feedback

Captured during sessions. Run `/reflect feedback` to review and save.

- (YYYY-MM-DD HH:MM) [behavior] <user's words, verbatim where possible>
- (YYYY-MM-DD HH:MM) [token] <one-line description of the moment + the lighter alternative>
```

Create the file if it doesn't exist.

### Inline confirmation

Tiny, in italics, then continue the work:

> User: "Also, please stop opening every response with 'Let me…'"
>
> Claude: *(noted as feedback: stop opening responses with "Let me…")* — back to the wireframe…

For token captures, similar:

> User: "Here's the full PRD again [pastes 8k tokens]…"
>
> Claude: *(noted: PRD pasted inline — could read from Linear link next time)* — reading it now…

**Don't ask "want me to park this?"** — by the time they answer, the next thought has displaced it. Capture and move on. `/reflect feedback` is the review surface.

The bar is **permissive but not noisy**: catch the feedback-shapes and clear token-heavy moments, skip pure conversation. If genuinely unsure, ask in three words: *"Capture as feedback?"*

## How to dispatch the agent

Use the `Agent` tool with `subagent_type: reflection-observer`. Pass a prompt that includes:

- The mode (`profile` or `tune`)
- The recency window (e.g., "last 14 days, capped at 10 sessions")
- What categories of observations to return (for `tune`, include `token_patterns` explicitly)
- A reminder: read-only, return raw observations anchored to sessions, no synthesis

The agent's return is a structured bundle. **The skill does the synthesis** — don't pass the agent's output through to the user unchanged.

## When the user is reflecting outside the formal modes

Proactive trigger phrases map to the closest mode. Confirm the mode in one short line before running: *"Sounds like a profile read — want me to look at the last two weeks?"*

| User said something like… | Run mode |
|---|---|
| "what have you learned about me", "what patterns do you notice" | `profile` |
| "what could I have told you upfront", "was there anything unclear", "what could we have done better" | `session` |
| "given what you know about me, how should I approach…" | `kickoff` |
| "what should I add to my preferences", "am I underusing features", "what's running through too many tokens" | `tune` |
| "what feedback have I given you", "did you catch all that", "let's go through the notes" | `feedback` |
