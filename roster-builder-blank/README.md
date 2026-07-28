# roster-builder

Builds a shared list of who's on your team — through a short guided conversation — and then keeps that list current by watching your team's Slack channel.

## Why this exists

Skills like weekly-update and critique-leaderboard each need to know who's on the team and which squad each person belongs to. Without a shared roster, every skill keeps its own list and they drift apart. This skill builds one roster file, and the other skills read from it.

## What building looks like

Say "build a roster for my team" and it walks through:

1. **Your team's name.**
2. **Your team's Slack channel.** Collected first because it's both the best starting list and what the skill watches later for new arrivals.
3. **A first pass at the list** — from the Slack channel, a recurring calendar invite, a Google Group, or anything you paste in. Every source over- or under-counts a little, so —
4. **You confirm the team.** Add or remove people, fix names, and flag anyone whose name shows up wrong in transcripts (a "Mika" who gets transcribed as "Micah") so other skills can match them correctly.
5. **Label your sub-teams.** Whether you call them squads or product teams, the skill takes a guess at who's on which and you correct it.
6. **Done.** The roster is written and the skills that use it can be wired up. It'll offer to publish the roster as a Slack canvas in your team channel and to set up the monthly self-check.

## The Slack canvas

If you opt in, the roster gets published as a canvas your team can pin to the channel: squads with tappable @-mentions, and a note inviting anyone to edit it. Edits go both directions. When the roster changes through the skill, the canvas is updated. When someone hand-edits the canvas, the monthly check notices and carries the change into the roster after you confirm.

## Staying current

On request or every 30 days, the skill looks at the Slack channel — new members, "welcome!" posts, self-intros, farewells — and proposes changes. Nothing is applied until you say yes, and people you've said no to once are remembered so you're not asked about them again. When you confirm a new member, it can draft a short Slack note confirming they're on the roster (you approve before anything is sent).

## Good to know

- The roster file is plain JSON and hand-edits are fine. If this repo belongs to your team, commit it so everyone shares one list; in a shared skills library it stays out of git, and the canvas serves as the team-facing copy.
- Slack won't let the skill pin the canvas for you, so it will remind you to do that one step by hand (open the canvas, then Share it to your channel).
- Removals are never automatic. Someone disappearing from the channel gets flagged for you, not deleted.
- See `roster.example.json` for what the finished file looks like.
