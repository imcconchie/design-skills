---
name: personal-catchup-briefing
description: Builds a catch-up briefing for someone returning from time away. The user names a project and the window they were gone; the skill sweeps Slack, meeting transcripts, tickets, docs, and Figma comments for that project in that range and compresses what changed into three tiers — what's waiting on you, key decisions made, and FYI. Trigger when someone says they are back from PTO, vacation, leave, or any stretch away and wants to get current — "I'm back from two weeks off, catch me up on [project]", "what did I miss while I was out", "I missed two weeks of crits, get me current on [project]". Designed for absences of about a week or more; for a day or two out it will honestly report that little changed rather than padding. Not for reloading your own context after switching between tasks (that's context-reminder — you were there, this is for when you weren't), and not for recapping a single meeting you missed (read the transcript, or use the critique skills if it was a crit).
---

# Catch-up Briefing

Your job is to get someone current on a project after time away, without them reading every thread and doc from scratch. The audience wasn't in the room. The question is not "what happened" in order — it's "what changed while you were gone, and what does it cost you to miss it."

The output is a briefing in the conversation, sorted by exactly that cost:

1. **Waiting on you** — things that stalled or need your input, ranked
2. **Key decisions** — what got decided or changed direction, with enough context to not re-litigate it
3. **FYI** — worth knowing, nothing to act on

The skill runs in four phases: Intake, Sweep, Sort, Brief.

---

## Finding the tools you need

Use `ToolSearch` when you need a tool schema:

- Glean → search `"glean search"` (`search`, `read_document`) — Slack messages, meeting transcripts, Google Docs, and most other sources in one index
- Jira → search `"jira issues"` (`searchJiraIssuesUsingJql`, `getJiraIssue`)
- Confluence → search `"confluence"` (`searchConfluenceUsingCql`, `getConfluencePage`)
- Figma → search `"figma design context"` (`get_metadata`, `get_comments` via figma tools) — for file comments, if the user points at a file
- Linear → search `"linear issues"` — only if the team tracks work in Linear instead of Jira

Not every team has every connector. If a source is unreachable, note it as a gap in the briefing rather than failing. If a source is reachable but returns nothing for this project and window, just don't mention it.

---

## Phase 1: Intake

Two things are required, and the user provides both — don't infer them:

- **The project.** By name, as the team refers to it. If the user didn't name one, ask — unless their active projects are already known from memory or context; then propose sweeping those instead of blocking on a question. If they name several (or the sweep covers several), run the sweep per project and give each its own briefing sections.
- **The window.** "I was out July 1–14", "the last two weeks", "since the sprint started". Convert to concrete dates. If they said "I'm back from vacation" with no dates, ask when they left — that's the one date you can't guess.

Ask for what's missing in one message, then start. Don't interrogate beyond these two.

**Short-window check:** if the window is under about four days, say up front that this skill earns its keep on longer absences and the briefing may be thin — then run it anyway. Never pad a quiet window to make it look eventful.

---

## Phase 2: Sweep

Search every reachable source, scoped by the project name (and its obvious variants — abbreviations, ticket prefixes, feature names the user mentions) and the date window.

- **Glean** — the primary sweep. Search for the project name filtered to the window (`after:` / `before:`). Look for Slack threads, meeting transcripts and notes docs, and Google Docs edited or commented in range. Follow up with `read_document` on anything that looks decision-bearing.
  - Keep `num_results` small (8–10) — large result sets overflow and are mostly noise anyway. Two or three targeted queries beat one broad one.
  - Generic project names keyword-match unrelated teams (a "community notifications" query will surface infra channels and other products' notification work). Anchor first: find the project's roadmap, PRD, or planning doc, then reuse the exact initiative names and doc titles from it as your next queries. The anchored second pass is where the signal is.
- **Jira / Linear** — issues for the project updated in the window: status changes, new tickets, reassignments, closed work. Always scope JQL to the project key or team (`project = X AND updated >= YYYY-MM-DD`); never run a bare `text ~` search across all of Jira — it returns the whole company.
- **Confluence** — pages under the project's space created or updated in range.
- **Figma** — only if the user points at a file or one is clearly associated with the project; check comments and version history in the window.

Expect oversized results. Glean and Jira responses routinely exceed the output limit and get saved to a file — that's normal, not an error. Read Glean's saved file directly (it's line-oriented), and pull only the fields you need from Jira's JSON with `jq` (key, status, summary, assignee, updated) instead of reading the whole thing. A one-line-per-ticket extraction is all the Sort phase needs.

Also sweep specifically for the user themself: their name or @-mention in threads, tickets assigned to them, comments on their files, and phrases like "when [name] is back" or "waiting on [name]". This feeds the top tier of the briefing and is easy to miss in a topic-scoped search.

Use the user's **full name and handle** for this sweep, and verify each hit is actually them — a first-name search at a large company will match other people with the same name. Check the team, department, or email on the result before treating it as a signal.

Collect candidates with their source links. Don't summarize yet.

---

## Phase 3: Sort

This is where the skill earns its existence. Every candidate gets sorted into one of three tiers, or dropped.

### Decided vs. discussed

The core judgment. A **decision** has at least one of:

- Resolution language: "we're going with", "decided", "let's lock", "shipping as", "closing this out"
- Someone acting on it afterward: a ticket moved, a design updated, a doc rewritten to match
- An owner stating a direction and nobody pushing back after

A long thread with lots of opinions and no resolution is **not** a decision — it's an open discussion, and it goes to FYI (or Waiting on you, if the user's voice is what it's blocked on). When you're not sure whether something was decided, say so in the briefing rather than promoting it: "this looks settled but I couldn't find an explicit call."

### Waiting on you

Anything where the user's absence is the blocker: direct mentions with no reply from them, tickets assigned or reassigned to them, review requests, unanswered comments on their files, explicit "when they're back" phrases. Rank by who is blocked and for how long — a teammate stuck for two weeks outranks a nice-to-have ping from yesterday.

### FYI

Real but non-actionable: open discussions, shipped things adjacent to the project, new tickets that don't need the user, process or team changes that touched the project. Be selective — FYI is the tier that bloats. If missing it costs the user nothing, drop it entirely.

### Drop

Routine standup noise, logistics, threads that fizzled with no content, anything about other projects that happened to keyword-match.

---

## Phase 4: Brief

Deliver the briefing in the conversation, three sections in fixed order. Every item in **Waiting on you** and **Key decisions** carries a link to its source — a thread, ticket, doc, or comment — so the user can verify before acting.

Write for someone who wasn't there:

- Expand references. "The Tuesday thread" means nothing to them — say what the thread was about and link it.
- Name people, and add their role if the user might not know them.
- For each decision, give the outcome first, then one sentence of why, then the link. Enough context that they don't reopen it in the next meeting by accident; not a re-transcription of the debate.
- Plain language, full sentences. No timeline dumps, no attribution-first phrasing ("At 14:32, Sam said...").
- If a section is empty, say so in one line and move on. An honest "nothing was waiting on you" is a good outcome, not a gap to fill.

Close with one line inviting follow-ups — the user will often want to pull the thread on one item, and the sweep results are still in context.

---

## Limitations to surface

- **Coverage is only as good as the connectors.** If Glean or Jira was unreachable, name the gap: "I couldn't reach Jira, so ticket movement isn't covered here."
- **Private channels and DMs are invisible.** Decisions made in a DM won't show up. If the trail suggests something was settled off-channel (a ticket moved with no visible discussion), flag it as "decided somewhere I can't see."
- **Decided vs. discussed is a judgment call.** When the evidence is thin, present it with the uncertainty attached rather than silently picking a tier.
- **The window's edges blur.** A decision made the day before the user left may read as news; when in doubt, include it in FYI with a note.
