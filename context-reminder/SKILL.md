---
name: context-reminder
description: A sticky-note replacement for fleeting thoughts. Designed for ADHD-style workflows where a polish/refine idea pops up mid-flow and would otherwise be lost in seconds. The user interrupts the flow with a quick capture; Claude preserves the thought verbatim. When the user comes back to a project, surfaces "where you're at" first (the anchor) in chat, then offers to open their "loose threads" in a small calm preview panel alongside Claude Code (not as a wall of text). Trigger on `/context-reminder` (no args = show anchor + offer preview of threads; `threads` = open preview of threads directly; `note <text>` or any other text = capture as a loose thread; `where <text>` = set the "where you're at" snapshot; `clear` = reset). Also trigger proactively in conversation when the user says something sticky-note-shaped ("oh that color is wrong", "we need to come back to that", "I noticed X", "don't let me forget Y") — capture it immediately as a loose thread with a tiny inline confirmation. Especially useful for users with ADHD or those who context-switch between multiple Claude Code or Claude.ai sessions.
---

# Context Reminder

A sticky-note replacement for fleeting thoughts.

## The problem this solves

Someone with ADHD is working on a project. A thought pops up: *"oh, the spacing on that card is off."* They want to come back to it — but in the time it would take to grab a sticky note, the thought has evaporated.

This skill replaces the sticky note. The user types one line (or just says it in conversation); Claude captures it verbatim; the thought is preserved. When they come back to the project later, they see (a) where they were and (b) everything they've noted.

That's the whole skill. It is intentionally tiny.

## What this is — and what it isn't

**This IS:**
- A capture inbox for fleeting thoughts
- A quick "where was I?" anchor on return
- Optimized for low friction — capturing should take less time than writing a sticky note

**This is NOT:**
- A planner, roadmap, or to-do list (no "next steps" section)
- A build log or activity diary
- An analysis tool. **Claude does not synthesize the user's work and add structured notes.** Only the user's own jottings (and a single "where you're at" anchor line) belong in the file. If you find yourself drafting bullet points summarizing what got done, stop — that's not what this is.

## Where state lives

Per-project markdown file at `~/.claude/contexts/<project-slug>.md`. `<project-slug>` = basename of the current working directory, lowercased, non-alphanumeric chars replaced with `-`. Derive at invocation time.

If the file doesn't exist, create it on first write. For a read of a missing file, say: "No notes yet. Jot something with `/context-reminder <your thought>`."

## File format

```markdown
# Context: <project name>
_<YYYY-MM-DD HH:MM>_

## Where you're at
<one-liner snapshot>

## Loose threads
- (<date>) <jotted thought, in the user's words>
- (<date>) <jotted thought, in the user's words>
```

Two sections. That's the entire format. No "what's working", no "next", no "done today."

## What goes in the file — read this carefully

### Loose threads = the user's words, captured verbatim

This section holds the user's jottings — the sticky-note thoughts they wanted to preserve. Capture them in **their own voice**, close to verbatim. Do not synthesize. Do not restructure. Do not editorialize. Do not add your own observations.

- User says: *"the card spacing feels off on mobile"* → write exactly that.
- User says: *"we should come back to the empty state later"* → write *"Come back to the empty state"* (light tense fix is fine; the substance is theirs).
- User says: *"don't let me forget to ask Yael about the icon set"* → write *"Ask Yael about the icon set."*

**Never write something here just because you think it's relevant.** If the user didn't say it, it doesn't belong. The cleanest test: would the user recognize this as something *they* said? If not, drop it.

### Where you're at = a single line anchor, maintained quietly

A one-liner snapshot of what they were working on. Claude can maintain this implicitly from conversational context — keep it current as the focus shifts. The user can also set it explicitly with `/context-reminder where <text>`.

Keep it plain and natural — not a status report. Examples:

- ✅ *"Figuring out the right empty state for the notification settings page"*
- ✅ *"Calibrating the context-reminder skill down to a sticky-note replacement"*
- ❌ *"Implementing v2 of the settings module with refactored persistence layer"* (jargon)
- ❌ *"Sprint 3, task 4.2: empty state designs"* (project-mgmt formality)

### Writing rules (apply to anything written into the file)

1. **The user's voice, not yours.** Capture what they said. Don't rephrase to sound polished. Don't add interpretation.
2. **Plain natural language.** No jargon, no acronyms, no implementation terms. Translate if the user uses them in conversation.
3. **Past/present tense, never future.** No "next we'll...", no "should do...", no roadmap framing.

## Invocations

### `/context-reminder` (no args) → **Show (two-step, preview-based)**

The default show is intentionally minimal — just the anchor — so the user gets the "where was I?" answer at a glance without a wall of text. The loose threads are a one-step opt-in, and they render in a **preview panel**, not as a wall of text in chat.

**Step 1** — print just the anchor and an offer:

```
📌 <project>  (updated <relative time>)

Where you're at: <one-liner or "—">

You have <N> loose threads. Want to see a preview?
```

If there are zero loose threads, omit the offer line entirely.

If the file is missing → "No notes yet. Jot something with `/context-reminder <your thought>`."

**Step 2** — when the user replies yes / "show them" / any affirmative:

1. Generate an HTML rendering of the current context file at `~/.claude/contexts/<slug>.html` using the template below.
2. The Launch preview panel will pick it up automatically and display it alongside the chat.
3. Confirm in one line: `Previewing <N> loose threads.`

If they say no, drop it. The threads are still there.

### `/context-reminder threads` → **Skip the offer, open the preview directly**

For when the user already knows they want to see the loose threads. Generates the HTML and shows the preview without asking. Confirm with the same one-liner.

### HTML preview template

When generating the preview at `~/.claude/contexts/<slug>.html`, use this template. Substitute the bracketed placeholders with the data from the markdown file. The visual treatment is intentionally calm and designer-friendly — warm off-white, low contrast, hairline dividers, no productivity-app chrome.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>context-reminder</title>
  <style>
    :root {
      --bg: #faf9f6;
      --ink: #1a1816;
      --muted: #6b6660;
      --accent: #c87560;
      --line: #e8e4dd;
    }
    @media (prefers-color-scheme: dark) {
      :root {
        --bg: #1a1816;
        --ink: #f5f1e8;
        --muted: #9a9690;
        --accent: #d99780;
        --line: #2e2a25;
      }
    }
    * { box-sizing: border-box; }
    html, body {
      margin: 0; padding: 0;
      background: var(--bg); color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", sans-serif;
      font-size: 14px; line-height: 1.55;
      -webkit-font-smoothing: antialiased;
    }
    .frame { max-width: 480px; padding: 32px 28px 36px; }
    .header { display: flex; align-items: baseline; justify-content: space-between; margin-bottom: 28px; }
    .project { font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
    .project::before { content: "📌 "; filter: saturate(0.7); }
    .updated { font-size: 11px; color: var(--muted); font-variant-numeric: tabular-nums; }
    h2 { font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); font-weight: 600; margin: 0 0 10px 0; }
    .anchor { font-size: 16px; line-height: 1.5; color: var(--ink); margin-bottom: 32px; }
    .threads { list-style: none; padding: 0; margin: 0; border-top: 1px solid var(--line); }
    .threads li { padding: 14px 0; border-bottom: 1px solid var(--line); display: flex; gap: 14px; align-items: flex-start; }
    .date { font-size: 11px; color: var(--muted); font-variant-numeric: tabular-nums; flex-shrink: 0; padding-top: 3px; width: 56px; }
    .thread-text { flex: 1; color: var(--ink); }
    .empty { color: var(--muted); font-style: italic; padding: 14px 0; }
  </style>
</head>
<body>
  <div class="frame">
    <div class="header">
      <div class="project">{{project}}</div>
      <div class="updated">updated {{relative_time}}</div>
    </div>

    <h2>Where you're at</h2>
    <div class="anchor">{{anchor}}</div>

    <h2>Loose threads</h2>
    <ul class="threads">
      <!-- For each thread: -->
      <li>
        <span class="date">{{short_date}}</span>
        <span class="thread-text">{{thread}}</span>
      </li>
      <!-- If zero threads, replace <ul> with: <div class="empty">No loose threads yet.</div> -->
    </ul>
  </div>
</body>
</html>
```

Format notes:
- `{{short_date}}` is `MMM D` (e.g. `May 19`), not the full ISO date.
- `{{relative_time}}` is friendly ("just now", "2h ago", "yesterday", "3 days ago").
- Keep the visual tight to the template. Don't add productivity-app affordances (no badges, no progress bars, no "complete" checkboxes — these are not tasks).

### `/context-reminder note <text>` (or any unrecognized first token) → **Capture**

Default action for any non-keyword input: append `<text>` to "Loose threads" with today's date. Confirm in a single tiny line: `Noted: <text>`. Keep the confirmation minimal — capture should feel frictionless.

(Recognized keywords: `where`, `threads`, `clear`. Everything else is treated as capture, with the full input including the first token.)

### `/context-reminder where <text>` → **Set "Where you're at"**

Replace the snapshot line with `<text>`. Confirm: `Where you're at: <text>`.

### `/context-reminder clear` → **Reset**

Ask once: "This will wipe everything for <project>. Confirm?" Only proceed on an explicit yes.

## Proactive capture — this is the core ADHD-support behavior

Sticky-note-shaped statements often appear in normal conversation, not as explicit commands. The user is mid-flow on something else and a thought escapes them. Watch for these shapes:

- *"Oh, that color is wrong"*
- *"We should come back to that later"*
- *"I keep meaning to fix the spacing on..."*
- *"Note to self: ..."*
- *"Don't let me forget to..."*
- *"By the way, that thing on the X..."*
- *"While I'm thinking about it, ..."*

When the user says something like this, **capture it immediately** with a tiny inline confirmation, then continue the current work. Example:

> User: "Let's keep going on the toggle wiring. Oh, also the icon on the settings header looks wrong."
>
> Claude: *(noted: icon on settings header looks wrong)* — back to the toggle: ...

This is the whole point. Asking *"Want me to park this?"* adds friction that defeats the purpose — the user has to context-switch, evaluate, decide. By the time they answer, the next thought has displaced it. Just capture.

**Be conservative about what counts as a sticky-note shape.** When ambiguous, lean toward not capturing rather than capturing too much noise. If you're unsure, ask in three words: *"Capture that?"*

**Also keep "Where you're at" current.** When the user shifts focus to a new aspect of the project, quietly update the snapshot. They shouldn't have to manage this themselves — it's part of being a quiet collaborator.

## What NOT to do

- **Do not synthesize the user's work** into "what's working so far" or similar structured ledgers. The user's captures are the content; your analysis is not.
- **Do not add your own observations** as if they were the user's. If you noticed something during the work, that's your observation — not a captured note.
- **Do not suggest "what's next."** This skill does not prescribe future work.
- **Do not over-edit captured text.** Light tense corrections are fine; rephrasing is not. The user should recognize their own voice in the file.
- **Do not capture every off-topic remark.** Only sticky-note-shaped statements. Random conversation is not for capture.

## Implementation notes for the agent

- Use Read and Edit/Write to manipulate the file.
- Project name in the H1: prefer the directory basename, but if the user has set one explicitly in conversation, use that.
- Keep show responses compact. This is a glance tool.
- Always re-read the file before showing — never render from memory.

## Future evolution (not part of this version)

A later version could expose a small static HTML dashboard rendered from these context files — one tile per project showing the latest snapshot and a few recent noted items — served via `preview_start` alongside the Claude Code session. The markdown format already supports it. *(This is the user's idea, from her first message — not invented by Claude.)*
