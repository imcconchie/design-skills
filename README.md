# design-responsibilities-skills

A growing library of Claude Code skills that help anyone take on **product design responsibilities** — whether or not "designer" is in their title.

## Who this is for

Product designers who want to move more efficiently and effectively. Engineers shipping UI without a designer. PMs scoping projects. User researchers turning findings into action. Content designers aligning copy with flow. Product designers are a primary user, but the goal is to support the *work* of product design wherever it happens.

The skills here help with things like:

- Design process and project scoping
- Cross-functional collaboration
- Design quality and feedback
- Running design work faster in Claude Code
- Workflows that turn fuzzy starts into shippable outcomes

## Skills

| Skill | What it does |
|---|---|
| [design-feedback-companion](design-feedback-companion/SKILL.md) | A designer's read on UI built without one. Drop in a screenshot, PR, spec, or ticket and get lens-organized feedback with inline markers ([Fix] / [Discuss] / [Win] / [Pattern]), plus an optional paste-ready paragraph for PR/Slack and an annotated redline of the screenshot. |
| [design-project-planner](design-project-planner/SKILL.md) | Pulls together every findable input for a design project (PRD, tickets, research, comps, data) and returns a calibration plus a steps-led plan, with an optional calendar-grounded shape of the week. For when you'd otherwise jump straight to pixels. |
| [personal-context-reminder](personal-context-reminder/SKILL.md) | A quick "where am I in this work?" anchor — pitched at the goal and feature level, not the session play-by-play. Captures loose threads as they come up mid-flow ("oh that color is wrong", "don't let me forget Y") so passing thoughts don't get lost. Useful when juggling multiple sessions or coming back to a project after a meeting. |
| [personal-reflect-with-Claude](personal-reflect-with-Claude/SKILL.md) | Five short modes for stepping back and looking at *how* you're working with Claude, not just *what* you're working on: `profile` (what Claude has learned about you), `session` (two-sided debrief of the work just done), `kickoff` (frame something new before starting), `tune` (preferences to add, features underused, token-heavy patterns), and `feedback` (review captured feedback and save what should stick). |
| [weekly-update](weekly-update/SKILL.md) | Builds your weekly status update from the week's work (past sessions, Linear, Figma), shows it to you to confirm and add anything missed, then appends one clean slide to a shared team deck that rolls up to leadership. Built so a whole team can each run it and the deck assembles itself — with optional scheduling to auto-post each week. |
| [weekly-update-blank](weekly-update-blank/SKILL.md) | Team-agnostic starter edition of weekly-update: all the machinery, no team baked in. A lead runs the one-time setup (Slack channel → roster via roster-builder → roles → deck created from the org starter template) and their team gets the same auto-gathered weekly-update deck. The blank edition is the copy that stays in this repo; configured team instances fork from it. |
| [critique-feedback](critique-feedback/SKILL.md) | Synthesizes feedback from a design critique and sends it as a Slack DM to each presenter. Reads a meeting transcript, identifies who presented, extracts what the room said about their work, and writes a warm, plain-language summary they can actually use. |
| [critique-leaderboard](critique-leaderboard/SKILL.md) | Tracks design team members' attendance and participation in critique — who showed up and who shared work — and surfaces it as a per-designer record. Useful for 1:1s, nudges, or team visibility. Results can be appended to the team signup doc. |
| [personal-agentic-process-review](personal-agentic-process-review/SKILL.md) | A personal check-in on how AI is actually showing up in your design practice, based on your real session history. Classifies work by value created (Unblocked, Accelerated, Expanded, Built for next time) and depth of use. Output is a short honest reflection — not a score, not a to-do list. |
| [personal-daily-journal](personal-daily-journal/SKILL.md) | A personal end-of-day update skill that gathers what you worked on, drafts an update in your format, lets you review and edit it, then submits it wherever you send updates (Slack, Google Doc, local journal). |
| [content-design-review](content-design-review/SKILL.md) | Reviews UI copy against Yahoo's official content design guidance. Handles inline strings, file paths, or Figma selections; flags clear violations and surfaces judgment calls for review with a content designer. |
| [personal-catchup-briefing](personal-catchup-briefing/SKILL.md) | Gets someone current on a project after time away. They name the project and the window; the skill sweeps Slack, transcripts, tickets, docs, and Figma comments, then compresses what changed into three tiers: waiting on you, key decisions, and FYI. Built for the person who wasn't there — not a chronological digest. |
| [design-handoff-checkpoint](design-handoff-checkpoint/SKILL.md) | Pre-handoff review of a finished design — checks whether engineering could build it without guessing. Reports what's covered, what's missing (states, edge cases, behavior rules), and which design intent isn't recorded anywhere; each gap gets resolved, punted, or dropped, with optional posting to Jira, Linear, or the Figma file. |
| [design-decision-rationale-packager](design-decision-rationale-packager/SKILL.md) | Reconstructs why a design decision was made from Figma comments, Slack threads, and meeting notes, and packages it as a plain-language writeup for a stakeholder who wasn't in the room. You name the decision and point at the sources you know; it reads them, fills gaps with search, and hands back the writeup in chat. |
| [design-narrative-builder](design-narrative-builder/SKILL.md) | Turns the scattered artifacts behind finished design work (ticket, Figma, critique notes, decisions made along the way) into a presentation arc — why this, why now, what's next — framed for the audience it's going to. Arc and beat-by-beat outline first; speaker notes, deck support, and decision-rationale packaging as opt-in follow-ups. |
| [design-feedback-triage](design-feedback-triage/SKILL.md) | Sorts raw design feedback into must-address versus nice-to-have, with a one-line reason per item and flags for feedback that conflicts or is too vague to sort. Takes feedback however it arrives (pasted notes, transcript, Figma comments, Slack thread) and can deliver the sorted list to a doc, Slack, or the Figma file itself. |
| [enforce-figma-spacing](enforce-figma-spacing/SKILL.md) | Keeps a build faithful to its Figma design when translating a layout into code (or editing code built from one) — preserves padding, gaps, section spacing, Auto Layout, alignment, and sizing behavior instead of normalizing, simplifying, or snapping custom values to the nearest token. Flags any value it had to infer and reports what could not be verified. |
| [roster-builder-blank](roster-builder-blank/SKILL.md) | Blank starter template for a roster-management skill. Builds a shared team roster (names, emails, squads, name aliases) through a guided flow, then keeps it current by watching the team's Slack channel; skills like weekly-update and critique-leaderboard read from it instead of keeping their own lists. Copy and customize the inputs for your own team. |

## Using a skill

Clone the repo, then symlink each skill folder into your local Claude Code skills directory:

```bash
git clone https://github.com/yahoo-central-design/design-responsibilities-skills.git
cd design-responsibilities-skills
ln -s "$(pwd)/design-feedback-companion" ~/.claude/skills/design-feedback-companion
ln -s "$(pwd)/design-project-planner" ~/.claude/skills/design-project-planner
ln -s "$(pwd)/personal-context-reminder" ~/.claude/skills/personal-context-reminder
ln -s "$(pwd)/personal-reflect-with-Claude" ~/.claude/skills/personal-reflect-with-Claude
ln -s "$(pwd)/weekly-update" ~/.claude/skills/weekly-update
ln -s "$(pwd)/weekly-update-blank" ~/.claude/skills/weekly-update-blank
ln -s "$(pwd)/critique-feedback" ~/.claude/skills/critique-feedback
ln -s "$(pwd)/critique-leaderboard" ~/.claude/skills/critique-leaderboard
ln -s "$(pwd)/personal-agentic-process-review" ~/.claude/skills/personal-agentic-process-review
ln -s "$(pwd)/personal-daily-journal" ~/.claude/skills/personal-daily-journal
ln -s "$(pwd)/content-design-review" ~/.claude/skills/content-design-review
ln -s "$(pwd)/personal-catchup-briefing" ~/.claude/skills/personal-catchup-briefing
ln -s "$(pwd)/design-handoff-checkpoint" ~/.claude/skills/design-handoff-checkpoint
ln -s "$(pwd)/design-decision-rationale-packager" ~/.claude/skills/design-decision-rationale-packager
ln -s "$(pwd)/design-narrative-builder" ~/.claude/skills/design-narrative-builder
ln -s "$(pwd)/design-feedback-triage" ~/.claude/skills/design-feedback-triage
ln -s "$(pwd)/enforce-figma-spacing" ~/.claude/skills/enforce-figma-spacing
ln -s "$(pwd)/roster-builder-blank" ~/.claude/skills/roster-builder-blank
```

In Claude Code, you can then invoke a skill via its slash command (e.g. `/content-review`) or by describing the situation — each skill documents its own triggers in its `SKILL.md`. Symlinking keeps your local copy in sync with this repo, so `git pull` is all you need to get updates.

## Contributing

Anyone in the org can propose a skill. The bar is **organization-wide value**: skills should apply broadly to the product design responsibility at Yahoo, not encode practices specific to one team, surface, or codebase.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the full four-question checklist (responsibility, trigger, generality, quality evidence), skill structure, and submission flow. The short version:

**A good skill:**

- Solves a clear, recurring responsibility in product design work
- Has a specific trigger — someone reading its description should immediately know when to reach for it
- Generalizes across teams, products, and project shapes (or scopes its applicability honestly)
- Includes evals where relevant (see [`design-project-planner/evals/`](design-project-planner/evals) for an example)
- Plays nicely with other skills rather than duplicating them

**How to submit:**

1. Branch off `main` and add your skill in its own folder: `<skill-name>/SKILL.md`
2. Open a pull request describing the responsibility it covers and how you've validated it
3. PRs require one approval from a maintainer before merge

Personal experiments and team-specific skills live in your own `~/.claude/skills/` (or a team repo) until they've proven out and are ready to PR in here.

## Maintenance

Tooling, naming conventions, and Claude Code itself move fast. The maintainer reviews every skill in this repo **monthly** to catch broken triggers, stale references, or skills that no longer reflect current practice. If you spot something off in the meantime, open an issue or a PR.

A formal **quality and applicability checklist** is in progress — its job will be to make the "applies to the product design responsibility across the org, not just one team or repo" bar concrete enough to enforce in review. Until then, the criteria under *A good skill* above are the working bar.

## MCP connector requirements

Some skills call out to MCP servers. The currently shipped skills assume these connectors are available:

- **Glean** — `glean_default`
- **Linear** — `linear-server`
- **Figma** — `plugin_figma_figma`
- **Jira / Atlassian** — the Atlassian MCP connector (used by design-handoff-checkpoint for reading PRDs/tickets and posting to Jira)

If a connector isn't installed, the affected tool calls will fail gracefully and the skill will flag that source as a gap rather than crash. For full functionality, install:

- Glean MCP (Yahoo SSO)
- Linear MCP (run the auth flow once)
- Figma MCP (Anthropic plugin)

## Maintainers

Jasmine Christensen — jasmine.christensen@yahooinc.com
