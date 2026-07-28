---
name: roster-builder-blank
description: Builds and maintains a team roster — who's on the team, their email, sub-team (squad/product team), and known name aliases — through a guided flow, then keeps it current by watching the team's Slack channel for arrivals and departures. The roster becomes a shared file other skills (weekly-update, critique-leaderboard, and future ones) read instead of each keeping their own list. Trigger when someone wants to set up a roster ("build a roster for my team", "set up the team list"), when membership changes ("add [person]", "[person] left", "[person] moved to [squad]"), when someone asks who's on the team or a squad, on "run the roster check" or a scheduled roster refresh, and when another skill hits an unknown or misheard name that needs reconciling against the team list. Not for participation reporting (critique-leaderboard) or status updates (weekly-update) — those consume the roster this skill builds.
---

# Roster Builder

Several skills need to know who is on the team and how the team is subdivided. When each skill keeps its own list, the lists drift — a new hire shows up in one skill's output and is invisible to another. This skill builds `roster.json` (written next to this file) through a short guided flow, and then keeps it current.

This file stays generic — every team-specific fact (names, channels, what sub-teams are called) lives in `roster.json`, which doesn't exist until a team runs the builder.

## The roster file

`roster.json` holds:

- `team_name` — what the team calls itself.
- `group_label` — what this team calls its sub-teams: squads, product teams, pods. Use their word everywhere once you know it.
- `members` — each entry: `name`, `email`, `slack_handle`, `role`, `squad` (keyed `squad` regardless of `group_label`, so consumers have a stable field), `timezone`, optional `aliases` (see below), and any fields consumer skills park on a person (`figma_id`, `auto_post`) — carry those faithfully. Email is the join key other skills match on; never invent one — if a lookup can't confirm it, leave it empty and say so.
- `non_members` — people who appear in the team's spaces but are confirmed *not* on the team (guests, partners, alumni), each with a `reason`. This is the skill's memory: someone declined once stays declined until a human says otherwise, so the refresh never re-asks about the same people.
- `sources` — where the roster came from and, most importantly, `slack.channel_id` for the ongoing watch.
- `consumers` — files that keep a synced copy of `members` (see Sync).
- `refresh` — `interval_days` (default 30) and `last_checked`.

Where the file lives in git depends on the repo. If the skills repo belongs to one team, commit `roster.json` so everyone shares a single list. If the repo is a shared library used by several teams, keep `roster.json` out of git (ignored) so the skill ships blank — the canvas mirror then serves as the team-visible copy, and consumer syncs carry the data where it's needed.

**Aliases** are the names tools get wrong: a transcript bot hearing "Mika" as "Micah", a nickname, a maiden name in an old account. Any skill matching names against transcripts or comments needs these, and they're only ever discovered by a human noticing — so this file is where they accumulate. Store per member: `"aliases": ["Micah"]`.

## Building a roster (first run)

Run this as a conversation, one step at a time — it's a builder, not a form. At each confirm step, show your work and make editing easy.

**1. Team name.** Ask, or confirm a guess if context makes it obvious.

**2. Slack channel first.** Ask for the team's Slack channel before anything else, even if the member list will come from somewhere else — it's both the recommended source *and* the thing the ongoing refresh watches. Search for likely channels and propose rather than making the user type an ID.

**3. Pull candidates from a source.** Offer the options and let them pick what they trust most:
- **Slack channel** (recommended — already collected) — member list via the channel; over-includes guests and partners.
- **Calendar invite** — attendees of a recurring team meeting; over-includes guests, under-includes people who skip it.
- **Google Group** — often authoritative but goes stale after reorgs.
- **Something else** — a pasted list, a wiki page, an org chart doc. Take whatever they have.

Every source lies a little; say which way this one lies when you present the results.

**4. Confirm the team.** Present the candidate list and edit it together: remove people (removals that will keep appearing in the source go to `non_members` with a reason, so they stay removed), add people the source missed, and fix names. Fill each confirmed member's details from their Slack profile (email, full name, timezone) before asking the user for anything — ask only for what you couldn't find. Then ask the alias question once, concretely: "Do any of these folks show up under a different name in transcripts or comments — mishearings, nicknames?"

**5. Label the sub-teams.** Ask what the team calls them (squads, product teams, pods) and store it as `group_label`. Then make a best-effort first pass at assigning everyone — Slack profile titles, recent channel messages, any doc the user points at — and present it as a table with your uncertain guesses marked. This pass exists to give the user something to correct instead of a blank column; expect edits, and treat their corrections as the truth. Managers/leads may form their own group — ask rather than assume.

**6. Wrap up.** Write `roster.json`, show a compact summary of the final roster, and point at what it unlocks: skills like weekly-update and critique-leaderboard can now run against this list (offer to wire them up — see Sync). Offer the canvas mirror (below) and the ongoing refresh: "Want me to set up the 30-day self-check against #channel?"

## The canvas mirror (optional but recommended)

Offer to publish the roster as a Slack canvas — sub-team headings with live @-mentions, a short "edit freely" callout, and a "Last updated" date. The team pins it to their channel and gets a roster they can see and hand-edit without knowing the JSON exists. Store its `canvas_id`/`canvas_url` under `sources.slack`.

The canvas cuts both ways. **Outward:** after any applied roster change, rewrite the affected canvas sections and the date, so it never goes stale. **Inward:** hand-edits to the canvas are the highest-signal input the refresh has — a human already decided; the refresh just carries it into `roster.json`. Names on the canvas are Slack mentions, so resolve them to user IDs and profiles rather than parsing display text.

The API can create a canvas but cannot pin it to the channel, and an unpinned canvas is invisible — so always end this step by reminding the maker to do it by hand: open the canvas, then Share → the team channel (or add it as a channel tab). If a later refresh finds the canvas still isn't attached to the channel, nudge once more.

## Keeping it current

The refresh runs on request ("run the roster check") or on a schedule. To schedule: create a recurring task with whatever scheduler the session offers, every `refresh.interval_days` days, prompting "Run the roster refresh check from the roster-builder-blank skill."

1. If a canvas mirror exists, read it first and diff it against `members` — additions, removals, and squad moves made by hand on the canvas become proposals, presented as "someone edited the canvas" with the specifics.
2. List the members of `sources.slack.channel_id` and read channel history since `last_checked` (or ~45 days if unset).
3. Look for arrival signals — "X joined the channel" events, welcome posts ("welcome @X!"), self-intros ("hi, I'm the new product designer") — and farewell posts. An intro or welcome post is strong evidence; merely appearing in the member list is weak. Say which you have.
4. Classify every channel member: on the roster / in `non_members` / unknown. Unknowns become **proposed additions**, arriving with name, email, and title pre-filled from their Slack profile, plus a suggested `squad` if the welcome post names one.
5. Roster members absent from the channel, or mentioned in a farewell, become **flags** — never silent removals; people leave channels for boring reasons.
6. Present the diff (or "no changes" — the honest common case). Apply what's confirmed, send declined additions to `non_members` with a reason, sync consumers, and update `last_checked` either way.
7. When an addition is confirmed, offer to post a short confirmation in the team channel or as a reply to the welcome thread — "@X is on the team roster now" — drafted for the user to approve, never auto-sent. It closes the loop for the newcomer and tells the team the roster is alive.

A scheduled run with nobody there to confirm delivers the diff as its report and stops. An unattended edit trades a stale roster for a wrong one — worse, because nobody's checking anymore.

## Edits after the build

"Add Priya to Home", "Denise moved to News App", "Justin left", "Mika gets transcribed as Micah" — update `members` (departures move to `non_members`), then sync. Same rules as the build: look details up before asking, confirm removals, never invent emails.

## Sync

Each `consumers` entry names a JSON file and the key holding its copy of the roster. To sync: replace that array with `members`, minus roster-only fields (`slack_handle`, `aliases`, and anything that consumer doesn't use), preserving the consumer's formatting, and touch nothing else in that file. If the consumer's copy has a person or field the roster lacks, that's drift in the wrong direction — reconcile it *into* the roster, don't overwrite it away. Skills that can read files should read `roster.json` directly; `consumers` exists for skills that keep an internal copy and can't easily be repointed.
