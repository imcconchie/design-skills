# Gathering the week's work

Goal: recover what the person did this week with as little input from them as possible. Pull every available source in parallel, then hand a merged picture to the drafting step. Treat every source as best-effort — a missing or empty source is normal, not a failure.

## Date range

Compute the current week from the system date:
- **Week key** = the Monday of the current week, formatted `YYYY-MM-DD` (e.g. `2026-06-01`). Use this to label the week section and to build the per-person slide ID.
- **Range** = that Monday through today, or through Friday if today is Saturday/Sunday.

## Past Claude sessions

These capture Claude Code / Cowork work — often the richest source.

1. `mcp__ccd_session_mgmt__list_sessions` — list recent sessions, filter to ones updated within the range.
2. For sessions in range, read the title/summary. Use `mcp__ccd_session_mgmt__search_session_transcripts` if you need to confirm what a session was about or find sessions by topic.
3. You usually do **not** need full transcripts. Titles + summaries tell you which projects were touched and the broad strokes of what got done. Pulling full transcripts is slow and rarely changes the slide.

Roll these up into "projects touched" + "things that got done."

## Linear

Solid, fully auto-pullable source for issue-level progress.

1. `mcp__linear-server__get_user` with the "me" identifier to get the current person.
2. `mcp__linear-server__list_issues` filtered to assignee = me, updated within the range.
3. Note state changes that read as progress: moved to Done, moved to In Progress, newly created, or meaningful comments. Group issues by their Linear project.
4. If helpful, `mcp__linear-server__get_project` for the human project name.

Map Linear projects to the same project buckets you got from sessions so the slide isn't fragmented.

## Figma

Figma has no global "files I edited this week" endpoint, so keep this light:

- `mcp__figma-console__figma_list_open_files` — what's open now.
- `mcp__figma-console__figma_list_slides` / `figma_get_focused_slide` — if they're in a Figma Slides or design file relevant to the week.
- Capture clean file/frame URLs for anything clearly part of this week. These become the slide's visual links.

Don't guess at Figma activity you can't see — the Confirm step is where the person adds the Figma work that didn't surface.

## Merging

Produce a small structured summary before drafting:

```
name: <person>
week_key: 2026-06-01
projects:
  - name: <project>
    bullets:
      - <concrete outcome>
      - <concrete outcome>
    visuals:
      - { type: "figma", label: "<screen name>", url: "<figma url>" }
      - { type: "screenshot", path: "<local png path>" }   # only if a preview was captured
```

Keep bullets to outcomes, not activity. "Decided final notification copy with PM" beats "had meetings about notifications."
