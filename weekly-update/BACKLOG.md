# Weekly-update — backlog

Captured from the team test run (June 2026). Organized by the three systems the skill is made of — **Input** (what it can see), **Judgment** (what it decides to feature), **Output** (the slide itself) — and tagged **Now / Next / Later**.

**Sequencing trap to respect:** don't remove the text-slide fallback until image *sourcing* is reliable. Forcing images before we can source good ones just makes the "image choice is poor" complaint worse. Image quality first, then retire text slides.

---

## Done (branch `gate-all-review-mode`)

- **Team-wide review gate — now reverted.** `config.gate_all` shipped as `true` (everyone gated while hardening) and has since been set back to `false`: per-role behavior is restored, so ICs post straight to the deck and only managers are gated. The flag stays in place as a team-wide kill switch if it's ever needed again.
- **Loud preflight connection check (interactive).** Every run now opens by naming which sources are connected and asking before gathering, instead of silently skipping a disconnected tool.
- **Deck reads no longer scale with the deck.** A run used to pull the *entire* presentation just to add one slide — fine at first, but the deck keeps every week forever, so that read balloons. Now it reads in three cheap tiers (recipes §2): static structure (templates, slots, layouts) from a one-time `deck_map` cache in config; a tiny object-IDs-only index to see what exists and where to insert (IDs are deterministic); and single-page reads only for the specific slide being refreshed. The full read survives as a rare self-healing fallback. **`deck_map` is pre-built and committed (Jul 2026)** off the live deck, so nobody pays the full read.
- **Concurrent-run scramble → pre-generated week scaffold.** The Friday rush scrambled the deck because many runs raced to build the same week frame at once. Now the week's frame (week divider → a squad divider per `config.squad_order` squad, Newsgroup Leads last → closer) is opened **once** — by a 10:00-PT-Friday scaffold pass, or lazily by the first run, guarded by the deterministic `divider_<week_key>` id. Per-person runs only drop their own project slides into their squad's existing section and never touch a divider. Recipes §3–§4, SKILL Scheduling.
- **Every squad gets its own section (incl. Yahoo Everywhere).** Squad dividers are now generated from `config.squad_order` for every squad with members, so nobody lands under the wrong squad's divider. Squad order is data in config, not hardcoded prose.
- **Three-slide cap per person.** One deck holds the whole team, so a person is capped at 3 project slides; when the gather yields more, the skill keeps the top 3 by impact and names the rest at Confirm to swap. SKILL Phase 2 + template-rules.
- **Figma frame → slide image, wired.** When a Figma link points at a specific frame (a `node-id` in the URL), the skill now renders that artboard via the **official Figma MCP export** (`download_assets`/`get_screenshot`, cloud-side from fileKey+nodeId — no Desktop Bridge, survives an unattended run), rehosts to Drive, and places it. A bare file link with no frame → **ask which frame, never guess** (leave the placeholder on an unattended run). Recipe in slides-recipes §5; gathering.md + template-rules image table + README updated. This is the first genuinely reliable auto-image path beyond a raw Drive/URL file.
- **Images — honest "auto vs. manual" documented.** Source-by-source table (template-rules "Images") + plain-language README note so expectations are right: reliable auto = a real image file the API can reach *or* an explicit-frame Figma link; web/Doc/GitHub shots need Claude-in-Chrome; chat-pastes must hit Drive first. Doesn't fully fix sourcing (nudging people to link the frame / drop a PNG is still the habit to build) — but the reliable paths are now real, not aspirational.
- **Google Slides/Drive connector DCR failure documented.** Team hit "does not support dynamic client registration" — the connectors were on Google's public endpoints, not the internal `mcp-gateway.ouryahoo.com` gateway. Fix + gotchas written into README Troubleshooting; preflight now recognizes the specific error instead of treating it as a generic reconnect. Per-user setup, not a skill-code bug.

---

## Now — cheap, high-leverage, no new infra

### Found + fixed during the deck_map pre-build (Jul 2026)
- **Stamps were inconsistent and the template tag collided.** Reading the live deck showed only ~31 of ~68 content slides carried a `weekly-update:stamp`, and nearly every posted slide carried `wu:template kind=…` because duplicating a template inherits its note. Two consequences: (1) template-discovery can't trust the tag — fixed by keying off the "Templates — do not present" section instead (recipes §2); (2) hand-edit protection is only as good as the stamp, so unstamped older slides weren't protected. Going-forward fix is in recipes §4b (replace notes with a kind-carrying stamp, don't append).
- **One-time cleanup — DONE (Jul 2026).** Re-stamped the **15** content slides that have deterministic ids (`wk_/divider_/squaddiv_/closer_<date>` — the ids a re-run actually targets) to `weekly-update:stamp:v1:kind=<kind>:<hash>`, stripping the inherited `wu:template` tag; library templates left with their bare tag. **Left alone: 18** legacy/orphan slides carrying the tag under non-deterministic ids (old duplicates + example scaffolding like `tproj1`/`exdiv0605`) — a re-run never looks those up, so stamping them does nothing. Fully normalizing them isn't worth a bulk edit; a future deck rebuild would clear them.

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
