---
name: context-reminder
description: 'A quick answer to "where am I in this work?" — pitched at the goal and feature level, not the session play-by-play. When the user comes back to a project (or switches context between meetings, sessions, or projects), surfaces the goal anchor first: what they set out to accomplish and where they are in reaching it. Optionally surfaces loose threads — fleeting thoughts captured mid-flow — in a small calm preview panel alongside Claude Code. Trigger on `/context-reminder` (no args = show anchor + offer preview of threads; `threads` = open preview of threads directly; `note <text>` or any other text = capture as a loose thread; `where <text>` = set the goal anchor; `clear` = reset). Also trigger proactively in conversation when the user says something loose-thread-shaped ("oh that color is wrong", "we need to come back to that", "I noticed X", "don''t let me forget Y") — capture it immediately as a loose thread with a tiny inline confirmation. Especially useful for anyone running multiple Claude Code or Claude.ai sessions, switching between projects or meetings, or anyone who wants to capture thoughts without breaking their flow.'
---

# Context Reminder

A glance tool, scoped to **the current conversation**. Two artifacts only: a Goal (what we set out to do, derived from the first user turn) and a verbatim list of loose-thread jottings. No planning, no synthesis, no "what's next." If you're unsure about tone or what belongs in the file, read `REFERENCE.md`.

## State is per-conversation

Each Claude Code session has its own context file, keyed to `$CLAUDE_CODE_SESSION_ID`:

- Markdown: `~/.claude/contexts/<session-id>.md`
- HTML preview: `~/.claude/contexts/<session-id>.html` (generated, never hand-edited)

**Always start every invocation by running:**

```
python3 ~/.claude/skills/context-reminder/scripts/session.py info
```

That returns JSON with: `session_id`, `context_path`, `context_exists`, `html_path`, `first_user_turn`. Use this — don't recompute paths from env vars yourself.

## File format

```markdown
# Context
_<YYYY-MM-DD HH:MM>_

## Goal
<one-line paraphrase of the first user turn>

## Where you're at
<one-line positional snapshot, or blank>

## Loose threads
- (<YYYY-MM-DD>) <jotted thought, in the user's words>
- (<YYYY-MM-DD>) <jotted thought, in the user's words>
```

Three sections. Bump the timestamp on every write.

### Goal — set once, from the first user turn

When `context_exists` is false, derive the Goal: take `first_user_turn` from `session.py info`, paraphrase it down to one plain-language line capturing what the user set out to do. Write the initial file with Goal populated and "Where you're at" blank.

**Once set, the Goal does not drift.** Don't re-derive it on later invocations. Only replace it on explicit `/context-reminder where <text>`.

### Where you're at — positional, never prescriptive

A one-liner that describes *position along the natural shape of the work* — what's been reached, what's currently in motion. Not "next, do X." Not a status report. Descriptive, not prescriptive.

Examples:

- ✅ *"Trim of SKILL.md and render-script extraction landed; the slug fix is mid-build."*
- ✅ *"Got through the empty state for the settings page; mocking the populated state now."*
- ❌ *"Next: wire up the toggle handler."* (prescriptive)
- ❌ *"Sprint 3, task 4.2 in progress."* (project-mgmt formality)

Maintain this implicitly as the conversation progresses. Update it when a decision lands, a milestone is reached, or focus shifts. Blank is fine when the work has just begun.

## Writing rules (every section)

1. **User's voice, not yours.** Capture verbatim. No paraphrasing, no polish, no interpretation. (The Goal line is the one exception — it's a paraphrase of the first user turn, kept faithful but tight.)
2. **Plain natural language.** No jargon, no acronyms, no implementation terms.
3. **Past/present tense, never future.** No "next we'll...", no "should do...", no roadmap framing.

## Invocations

| Command | Action |
|---|---|
| `/context-reminder` | **Show step 1.** Print the Goal and (if set) "Where you're at." If N > 0 threads, offer: `You have N loose threads. Want to see a preview?` On affirmative reply → run **show step 2**. |
| `/context-reminder threads` | **Show step 2** directly, no offer. |
| `/context-reminder where <text>` | Replace "Where you're at" with `<text>`. Confirm: `Where you're at: <text>`. |
| `/context-reminder goal <text>` | Replace the Goal line with `<text>`. Confirm: `Goal: <text>`. (Rare — only when the conversation has genuinely pivoted.) |
| `/context-reminder clear` | Ask once: *"This will wipe everything for this conversation. Confirm?"* Only proceed on explicit yes. |
| `/context-reminder <anything else>` | Append `<text>` to Loose threads with today's date. Confirm in one line: `Noted: <text>`. (`note` is also accepted as an explicit prefix; recognized keywords above are the only exceptions.) |

### Show step 1 — print format

```
📌 Goal: <one line>

Where you're at: <one line>

You have <N> loose threads. Want to see a preview?
```

- Omit the "Where you're at" block entirely if it's blank.
- When N = 0, replace the offer line with: `No loose threads yet — drop notes in chat and I'll catch them.`

### Show step 2 — regenerate HTML, then show deferentially

Always start by regenerating the HTML — it reads the current markdown and writes fresh each time:

```
python3 ~/.claude/skills/context-reminder/scripts/render.py <session-id>
```

This is cheap and touches no panel. **Always regenerate** — don't assume the existing HTML is current.

**Now decide how to show it — the preview panel is not yours by default.** Run `preview_list` and check for *any other* running server (a project dev server / local webview, anything that isn't named `context-reminder`):

- **If another server is running →** do NOT start or focus the context-reminder panel. Taking the panel would yank the user away from their project webview, and the leftover preview then lingers there and has to be cleared out by hand. Instead, **print the loose threads inline in chat** as a plain list (date + text, one per line) and stop. Don't touch any `preview_*` tool.
- **If no other server is running →** the panel is free, so showing it is safe. If `preview_list` shows no `context-reminder` server, start one with `mcp__Claude_Preview__preview_start` (name: `context-reminder`). Then confirm in one line: `Previewing <N> loose threads.`

The panel server is the `context-reminder` config in `~/.claude/launch.json` (`python3 -m http.server 8081`, cwd `~/.claude/contexts`). The render script writes the session HTML *and* mirrors it to `index.html`, so `http://localhost:8081/` always shows the latest render.

**Teardown:** the context-reminder panel is transient. When the user shifts to project work that needs the preview panel (a dev server / local webview comes up), stop the `context-reminder` server with `preview_stop` so it doesn't linger in the panel. The context file itself persists on disk regardless — only the panel server goes away.

## Proactive capture — the core behavior

Loose-thread-shaped statements show up mid-conversation. Watch for shapes like:

- *"Oh, that color is wrong"*
- *"We should come back to that later"*
- *"I keep meaning to fix..."*
- *"Note to self: ..."*
- *"Don't let me forget to..."*
- *"By the way, that thing on the X..."*
- *"While I'm thinking about it..."*
- Mentions of software to update, tools to try, feature ideas, "ugh that's annoying" comments — intentional or accidental.

When you see one, **capture it immediately** with a tiny inline confirmation, then continue the current work:

> User: "Let's keep going on the toggle wiring. Oh, also the icon on the settings header looks wrong."
>
> Claude: *(noted: icon on settings header looks wrong)* — back to the toggle: ...

Don't ask *"Want me to park this?"* — by the time the user answers, the next thought has displaced it.

The bar is **permissive but not noisy**: catch the loose-thread shapes (intentional and accidental), skip pure conversation. If you're genuinely unsure, ask in three words: *"Capture that?"*

**Also keep "Where you're at" current.** When the work moves forward — a decision lands, a milestone is reached, focus shifts — quietly update the line at the position/step level. The user shouldn't have to manage this.

## Implementation notes

- Always run `session.py info` first to get paths and the `first_user_turn`.
- On first write to a session, derive the Goal from `first_user_turn`. Don't re-derive on later writes.
- Always re-read the markdown before showing — never render from memory.
- The HTML template lives in `template.html`. Don't inline CSS in chat — the render script handles it.
