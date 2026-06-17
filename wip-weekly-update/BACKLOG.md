# Weekly-update — backlog

Captured from the team test run (June 2026). Organized by the three systems the skill is made of — **Input** (what it can see), **Judgment** (what it decides to feature), **Output** (the slide itself) — and tagged **Now / Next / Later**.

**Sequencing trap to respect:** don't remove the text-slide fallback until image *sourcing* is reliable. Forcing images before we can source good ones just makes the "image choice is poor" complaint worse. Image quality first, then retire text slides.

---

## Done (branch `gate-all-review-mode`)

- **Team-wide review gate.** `config.gate_all: true` — everyone is gated regardless of role; nothing posts without approval, scheduled runs hold + ping. One-line revert when the skill is solid again.
- **Loud preflight connection check (interactive).** Every run now opens by naming which sources are connected and asking before gathering, instead of silently skipping a disconnected tool.

---

## Now — cheap, high-leverage, no new infra

### Output (layout + bugs)
- **Caption text boxes too small.** Resize the caption blocks and turn on shrink-to-fit so descriptions don't overflow. *(feedback: text blocks not big enough; editing takes too long)*
- **Name/team too small to ground the slide.** Promote them into the main layout (bigger header band) and/or carry team on the week divider.
- **Square corners on image placeholders.** Switch templates to square corners to kill the manual masking/cropping step entirely. *(feedback: rounded corners require manual cropping)*
- **Default accent to Yahoo purple** on image placeholders / cards.
- **BUG — styling lost on fill.** Root-cause it: make the explicit-restyle method (set every style field from a known spec; never trust inherited bold) the *only* fill routine in the skill so it stops regressing.
- **BUG — team header always shows "Newsgroup Design."** The per-person team lookup (from the Newsgroup Design Onboarding doc) isn't actually running — it's defaulting. Make it resolve per person.

### Judgment
- **Rank by effort, then fetch visuals — not the reverse.** Pick the top 2–3 things by signal of time spent (session count + duration, # of Linear issues moved, recency) *first*, then source a visual for those. Stop letting "this one had a screenshot" promote a minor task.
- **Reframe the confirm prompt around impact.** Ask "what was the impact of each of these?" instead of "anything to add?" Turns activities into outcomes. *(feedback: summaries aren't valuable)*
- **Keep a minimal text fallback for now** (see sequencing trap). Make image the strong default; don't delete text slides yet.

---

## Next — needs the scheduling work or some build

### Input
- **Connection sweep ~30 min before scheduled runs.** The unattended version of the loud preflight check: wake/verify each person's MCP sources, and ping if something's still down so there's a window to fix it before the run fires. Pairs with turning on per-person Friday schedules.

### Output / sourcing
- **Pull images more seamlessly.** Nudge people to screenshot or tag relevant files *during* the week so there's something to feature. *(feedback: image choice is poor; images don't show the work)*
- **Build prototype links into image cards** so a slide can point at the real thing, not just a static shot.
- **Define image size requirements (WxH)** per slot to cut editing time.
- **Continuity / don't clobber hand-edits.** The stamp + don't-overwrite logic exists — verify it actually holds across re-runs so manual edits survive. *(feedback: make sure manual edits are committed)*

### Sequenced after sourcing is reliable
- **Retire the text-slide option** once images can be sourced well. *(feedback: defaults to text slide — remove it)*

---

## Later — bigger bets / not the skill's job alone

- **MCP auto-connector** (auto-connect when on VPN + Okta). Real, but platform/IT infrastructure — file as a separate ask, not skill work. *(feedback: connecting MCPs is a blocker)*
- **Claude for Google plugin** for image insertion — in IT review, no ETA. Track it; keep improving manual paths meanwhile.
- **Learn selection patterns over time** (Figma activity, correlation to time spent) to auto-pick stronger visuals.
- **True responsive layouts.** Lower priority than well-sized fixed templates, which are more reliable and get ~90% of the benefit. Revisit only if fixed templates prove insufficient.
