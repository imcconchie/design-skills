# Critique Participation

A skill for design managers and team leads. Cross-references your critique signup list against Zoom meeting transcripts to show who signed up, who actually showed, and who showed their work — across the past few weeks.

**Output**: A tiered participation snapshot — Stars (attending + showing work), Regulars (present, not sharing lately), and Gaps (no-shows, drifted, or absent entirely). Built so a manager can celebrate consistent contributors and gently nudge the quiet ones.

## Setup

Run `/critique-participation` and the skill will walk you through config if it isn't set yet. You'll need:

1. Where signups live — a Google Sheet URL or a Slack channel
2. Where Zoom transcripts are stored — a Google Drive folder or Glean

Once configured, `config.json` is saved and future runs are automatic.

## Usage

```
/critique-participation               — run for the default lookback window (4 weeks)
/critique-participation 6 weeks       — run for a custom window
/critique-participation session Jun 3 — evaluate a single session date
```

## What "showed work" means

The skill reads transcript text for work-showing signals: sharing a screen, being introduced to present, phrases like "here's what I've been working on." It's a heuristic — not perfect — so surface ambiguous cases rather than silently attributing or dropping them.

## Limitations

- Zoom transcripts don't always catch quiet voices or late joiners.
- First-name-only transcript entries can't always be matched to a team member.
- If transcripts aren't accessible, the report shows signup patterns only.
