# Yahoo News Group Design — AI tools & design environment

Welcome. This walks you through getting set up with the tools the News Group Design team uses day-to-day: Figma, Claude, Claude Code, Claude Design, Yahoo OS, UDS, Storybook/Chromatic, Atlassian, Glean, and the MCP connectors that let them all talk to each other.

> **News Group** is the umbrella for six design teams: **Home**, **Community**, **News**, **Weather**, **Yahoo Everywhere**, and **Games**.

Most steps take a few minutes. Access requests take a couple of days (your manager has to approve), so kick those off first thing and let them bake while you do the rest.

> **Heads up: VPN.** Most of these tools — and all of the MCP gateways — only work on the Yahoo Corp VPN. If something fails to connect, check VPN first. Use **Cisco AnyConnect** to connect; if you don't have it, ask IT or your onboarding buddy.

---

## Phase 1 — Kick off access requests (do these on day 1)

These all need manager approval, so file them all at once and they'll resolve in parallel.

- [ ] **Figma full seat** — post in [#tool-figma](https://ouryahoo.enterprise.slack.com/archives/C0272L5S6MV). Your manager approves through `yo/iiq` and the ticket closes once access is granted.
- [ ] **Claude, Claude Code, Claude Design** — go to `yo/iiq` → top-left "Manage user access" → select your name → add:
  - `ai-claude-premium` *(required — gives you Claude desktop + Claude Design access)*
  - `ai-claude-code` *(required — separate product)*
  - `ai-claude` *(check whether this is still needed; the source doc lists it but it may be folded into the others)*
  - Business rationale: e.g. *"prototyping for product design"*
- [ ] **Your team's code repo** (for Claude Code) — request via `yo/iiq`. Team → repo:

| Team | Repo |
|---|---|
| **Home** — /Home *(formerly "Core Experience")* | `yahoo-news/next` |
| **Home** — Home App | `yahoo-news/next` *(workspace within the monorepo; codename `homebot` lives at `yahoo-news/homebot` for the active prototype)* |
| **Community** *(formerly "Lightyear / Creators")* | `yahoo-content-management/cm-ui` |
| **News** — News App | `yahoo-news/aether` (Android rebuild in progress; iOS path TBD) |
| **News** — /News (desktop) + stragglers (D2c subscriptions, Enablement / Article Modules / Topic Front Ends, Premium Topics / Tentpole, Y100, Movies) | `yahoo-news/next` |
| **News** — Newsletter | `yo/zeta` (Zeta cloud interface) |
| **Weather** | `yahoo-weather/yahoo-weather-workspace` |
| **Yahoo Everywhere** *(formerly the business-development team)* | *(repo TBD — confirm with lead)* |
| **Games** | `yahoo-games/games-app` |

- [ ] **Chromatic** — go to `yo/chromatic-access` (or follow the [Chromatic Access Request](https://ouryahoo.atlassian.net/wiki/spaces/DevGuide/pages/780207583) Confluence page). Request via `yo/iiq` — it's a generic Chromatic request, no News-specific role. There's also a useful News-context how-to: [How to share Storybook links for PRs](https://ouryahoo.atlassian.net/wiki/spaces/YNews/pages/1060667505).
- [ ] **Atlassian** (Jira + Confluence) — most folks get an Atlassian account automatically as part of Yahoo onboarding. Confirm you can sign into `ouryahoo.atlassian.net`; if not, file a ticket via `yo/iiq`.
- [ ] **`mcp-oauth-proxy-prod-users`** — required for the Atlassian, Figma, and (eventually) Yahoo OS MCPs via Yahoo's Enterprise MCP Gateway. Request via `yo/iiq`. If you later hit a `401 "User is not assigned to the client application"` error, this is the fix — wait 1–2 hours after approval before retrying.
- [ ] **Yubikey** — `yo/RequestYubikey`. Per the Yahoo News Onboarding Hub, **all new hires should request one** since you'll need it to work in git repos. Your squad lead can confirm urgency.

While those are pending, move on to Phase 2.

---

## Phase 2 — Install desktop apps

- [ ] **Claude desktop**
  1. Go to https://claude.ai/
  2. Enter your `@yahooinc.com` email → "Continue with SSO" *(the SSO option only appears after you enter the email)*
  3. Download the desktop app, install, open, log in with SSO
  4. Optional: change your display name to your preferred name

- [ ] **Claude Code** — follow the [Yahoo Claude Code Starter guide](https://ouryahoo.atlassian.net/wiki/spaces/SCM/pages/859898204/Claude+Code+Starter). The install command shown there must be run inside Claude Code itself, not in your regular terminal. **All News Group designers should install this** — even if you don't expect to write code, several of our MCPs and skills run through it.

  1. **Clone the repo**

     ```bash
     git clone https://github.com/yahoo-central-design/design-responsibilities-skills.git
     cd design-responsibilities-skills
     ```

  2. **Run the setup script**

     ```bash
     bash claude-profile-setup.sh
     ```

     *What it does:* walks you through a few prompts — name, pronouns, team, communication preferences, and technical fluency — then writes your answers as a `## Claude Profile` block in `~/.claude/CLAUDE.md`. Safe to re-run; it replaces the existing profile block rather than duplicating it.

- [ ] **Figma desktop** — install once your seat request is approved.

---

## Phase 3 — Turn on Figma directories

Open Figma and toggle the libraries your team uses. Don't toggle everything — only what you actively need, or Figma gets noisy.

**Shared across News Group**
- [Iconography](https://www.figma.com/design/PVSsdT9z4uw7gg0JKMO8Ue/Icon-Library)

**Home** *(formerly Core Experience; now /Home + Home App)*
- [News Design System](https://www.figma.com/design/akr3rpbBCCjcdSwpi3xIrU/News-Design-System)
- [Yahoo News Components](https://www.figma.com/design/wiS8ATqFlKtgz2xK9RxddO/News---Components) *(WIP)*

*Note: these libraries were inherited from when "Core Experience" owned them. Design-system ownership may now be shifting between Home and News — flagged for the next freshness pass.*

**Community** *(formerly Lightyear / Creators)*
- [Lightyear](https://www.figma.com/design/2TP9JM2FB1uggbG3myWXCg/Lightyear-UDS--Design-System)

**News — News App**
- [App design system](https://www.figma.com/design/KhX4vFOUYNptKUoxyjotUY/News-App-Design-System--Apr-2026) *(WIP — currently blocked by new type ramp; will change a lot)*

**News — Newsletter**
- [Newsletter Design System](https://www.figma.com/design/3s6q1HoyR5nQHwrY1zzhiz/Newsletter-brand-kit) *(some components slightly out of date)*

**Weather**
- [Weather Design System](https://www.figma.com/design/DJU54fAAaI069wt3GsfS5l/Weather-Design-System) *(some custom components slightly out of date)*

**Yahoo Everywhere** — *(formerly the business-development team; no shared Figma directory listed yet — confirm with team lead)*

**Games** — Games has shared Figma files (Games Team Workspace + Brainstorming Team Figjam). See the [Games: Design Resources](https://ouryahoo.atlassian.net/wiki/spaces/YNews/pages/822870518) Confluence page for the links.

---

## Phase 4 — Connect MCPs (Claude's bridges to your tools)

MCPs are the connectors that let Claude reach into Figma, Glean, Jira/Confluence, UDS, Yahoo OS, etc. Set up all of them — this list is what every News Group designer needs.

### Figma MCP
**Now approved at Yahoo.** Available via the Enterprise MCP Gateway for Claude desktop, Claude Code, and other IDEs (Cursor, Codex). Follow the setup guide at [Figma MCP via Enterprise Gateway](https://ouryahoo.atlassian.net/wiki/spaces/PUBCLOUD/pages/1711374365). Browse the public catalog at https://www.figma.com/mcp-catalog/ for reference.

*Heads up: the Figma MCP refresh token has a **24-hour lifetime** — expect a re-auth prompt about once a day.*

### Glean MCP (search across Yahoo internal tools)
1. Open Claude desktop → click "Yahoo" in the bottom-left corner → **Settings**
2. **Connectors** → click **Connect** in the Glean row
3. Authenticate through Okta in your browser. Done.

### Atlassian MCP (Jira + Confluence)

*Atlassian is what Yahoo uses for tickets and internal docs — Jira for issue tracking (sprints, tickets, bugs) and Confluence for team wikis, design specs, and runbooks. As a designer, you'll mostly read Jira tickets to see what engineering is working on, and read/write Confluence pages for specs and team docs. The MCP connector lets Claude search and read those for you in chat — e.g. "summarize the open tickets in the News Design project" or "find the Confluence page about the new type ramp."*

**Path 1 — Claude desktop connector:**
1. Claude desktop → "Yahoo" (bottom-left) → **Settings** → **Connectors**
2. Click **Connect** on the Atlassian row → **Approve** in the browser
3. Choose site: `ouryahoo.atlassian.net` → **Accept**

**Path 2 — Claude Code via the Enterprise MCP Gateway** *(needed for skills and automations; requires VPN + the `mcp-oauth-proxy-prod-users` group from Phase 1):*

```bash
claude mcp add --scope user \
  --transport http atlassian https://mcp-gateway.ouryahoo.com/v1/atlassian/mcp \
  --header "x-atlassian-cloud-id: ouryahoo.atlassian.net" \
  --header "x-atlassian-jira-default-fields: assignee,description,priority,project,reporter,resolution,status,summary"
```

Then in Claude Code, run `/mcp` → select `atlassian` → **Authenticate** → sign in with your Yahoo account, choose `ouryahoo.atlassian.net`.

Verify: `claude mcp list` should show `atlassian` pointing at `https://mcp-gateway.ouryahoo.com/v1/atlassian/mcp`.

*Optional:* add `x-tools-filter` to the headers to load only the Jira/Confluence tools you use (keeps the tool count small).

Deep docs:
- [Atlassian MCP install guide (all IDEs)](https://ouryahoo.atlassian.net/wiki/spaces/PUBCLOUD/pages/1239777405)
- [Enterprise MCP Gateway user guide](https://ouryahoo.atlassian.net/wiki/spaces/PUBCLOUD/pages/1074135048)

### Linear MCP (issue tracking) *— new as of May 22, 2026*

*Linear is what some squads use for issue tracking instead of Jira. If your squad uses Linear (the Home App and Community squads do), install this MCP so Claude can read your tickets directly — same shape as the Atlassian MCP setup.*

Available via the Enterprise MCP Gateway. Endpoint: `https://mcp-gateway.ouryahoo.com/v1/linear/mcp`.

Follow the install guide: [MCP – Linear Installation Guide](https://ouryahoo.atlassian.net/wiki/spaces/PUBCLOUD/pages/1745027256).

### UDS MCP (Universal Design System)

*UDS is the engineering-facing layer of Yahoo's design system — the React + Tailwind components and tokens that engineers actually build with. Yahoo OS (next section) sits on top of UDS as the design-facing layer.*

Go to `yo/uds` for the full setup guide. For the Claude Code MCP specifically, follow [these instructions](https://www.uds.build/docs/tools/mcp-server#claude-code-setup).

### Yahoo OS MCP (design system knowledge)

*Yahoo OS is the design-facing master design system at Yahoo — brand-forward visual language, color tokens, components. The **Design Hub** ([designhub.figma.site](https://designhub.figma.site/)) is its documentation website: a human-readable site (hosted on Figma Sites) covering foundations like color and type, plus principles and component usage. Think of it as the "Storybook for the design side" — the companion to the Yahoo OS Figma library (where designers work) and the UDS code library (where engineers consume it). The Yahoo OS MCP, once live, will let Claude search Design Hub docs and look up Yahoo OS icons/components directly in chat.*

**Status as of mid-2026:** the Yahoo OS MCP is in the final stages of approval/integration (tracked in [STREAMLINE-784](https://ouryahoo.atlassian.net/browse/STREAMLINE-784)). Once it's live for general use, the install steps will be added here. Until then, browse the [Design Hub](https://designhub.figma.site/) directly and ask in [#design-ask](https://ouryahoo.enterprise.slack.com/archives/C07S2R793K6) for help.

**For News-specific design system questions**, Dulcie Cierebiej is the production-design intake contact; pings go in `#yahoo-os-news-design`.

### Other useful MCPs

These aren't strictly required but are worth turning on once you're past day-one setup — they make Claude much more useful day-to-day. Each connects via Claude desktop → Settings → Connectors:

- **Google Workspace** (Drive, Docs, Sheets, Slides, Calendar, Gmail) — for pulling design briefs, decks, meeting notes
- **Slack** — search and summarize threads, draft messages
- **GitHub** — read PRs, search code, useful for handoffs
- **Claude in Chrome** — lets Claude operate a browser tab (great for QA flows)

---

## Phase 5 — Set up Claude Design

Once `ai-claude` and `ai-claude-premium` are granted, log in to Claude Design at https://claude.ai/design.

1. Bottom-left corner → click your name → **Organization settings**
2. Open the third tab, **Design system**
3. Toggle on the design system you want to use

You can now prompt Claude Design to generate visuals that use your real components.

---

## Phase 6 — Add skills to Claude

Skills are reusable prompts/contexts that teach Claude how *you* design. You can add them via **Settings → Capabilities → Skills** on claude.ai. Either ask Claude in chat to write one for you, click the **+** icon and add a markdown file, or upload your own.

### News Group Design's own skills

These live in the `design-responsibilities-skills` repo on GitHub (a.k.a. "Githumi"). Clone it and symlink into `~/.claude/skills/` so they show up everywhere. Worth installing on day one:

- **`design-project-planner`** — give it a Linear ticket, a doc, or a Figma file, and it pulls together PRD, related comps, research, and produces a phase-based plan for a new design project.
- **`design-companion`** — give it a screenshot, PR, or ticket and it returns a designer's-eye critique organized by Visual / Usability / States / Consistency lenses. Great for collaborating with engineers without a designer.
- **`context-reminder`** — a memory tool for "where am I in this work" when you come back to a project mid-week. Captures sticky-note-shaped thoughts mid-flow.
- **`reflect`** — five short modes for stepping back and looking at *how* you're working with Claude, not just *what* you're working on: `profile` (what Claude has learned about you), `session` (debrief of the work just done), `kickoff` (frame something new before starting), `tune` (preferences to add, features underused, token-heavy patterns), `feedback` (review captured feedback and save what should stick).

**Try them first.** Once at least Claude + one MCP is set up, run `/design-project-planner` against one of your real Linear tickets or `/design-companion` on a recent PR — you'll feel the tools click much faster than reading about them.

### Building your own

Skills are just markdown files. Here are the kinds of things designers commonly build or look for:

- Design system spec, brand taste, product context — so Claude doesn't invent components, miss your aesthetic, or misunderstand your terminology
- Design critique frameworks, UX audit checklists (Nielsen's 10, etc.)
- Redline / handoff doc generators, competitive analysis templates

---

## Phase 7 — Get plugged into the team

A few non-tool things every new News Group designer should set up in their first week:

### Slack channels to join

| Channel | What it's for |
|---|---|
| `#design-group-news` * | Main News Group Design team channel — all designers, researchers, content strategists, design systems *(renamed from `#design-news` in May 2026)* |
| `#design-group-crit-news` * | Async crit thread — drop screens here for feedback *(renamed from `#design-crit-news` in May 2026)* |

| `#design-ask` | General design system questions across all of Yahoo (Brian Alfaro + central design team) |
| `#yahoo-os-news-design` | News-specific Yahoo OS design system requests (Dulcie Cierebiej) |
| `#tool-figma` | Figma access requests and tool questions |
| `#new-hires` | General Yahoo HR / onboarding questions |
| `#claude-users` | Broad Claude community channel at Yahoo |
| `#claude-ai-trial` | Enterprise approvals and MCP availability announcements |
| `#mcp-gateway-users` | Support channel for the Enterprise MCP Gateway |

\* *Private channels — your manager or onboarding buddy will add you.*

### Recurring meetings

- **News Design Crit (weekly)** — Wednesdays 1–2pm ET / 10–11am PT. Sign up to present via the [Design Crit Signup Sheet](https://docs.google.com/document/d/1egbMyP6GKAu8vtEyfWla7GfpXdhpR6WQD3HOxGadlqc).
- **Design Fridays** — passive showcase meeting; team-wide.

### Your per-new-hire context doc

Your manager or design lead will (or should) hand you a personalized onboarding doc — something like *"[Your name]'s Onboarding: [Your squad]"* — covering:

- **Strategy & context** — Yahoo + News strategy at the company / business-unit level (relatively static, refreshed yearly)
- **Your focus** — what your squad is working on right now (populated by your manager/lead)
- **Good to know** — adjacent initiatives, in-flight efforts, terminology
- **News ecosystem & user journey** — how the surfaces fit together (homepage, articles, hubs, newsletters, app, games, weather, creators)
- **User behaviors & UXR findings** — research summaries and design recommendations (mostly stable but evolves)
- **First 90 days plan** — meetings to set up, decks to watch, reads (squad-specific)

If you don't have one in your first day or two, ask your manager. *(This doc is currently maintained by hand — sources and strategy links tend to go stale. We're exploring ways to auto-refresh it from the latest non-private strategy docs.)*

### Other places to bookmark

- [Design Hub](https://designhub.figma.site/) — Yahoo's central design docs (foundations, tokens, components). Also reachable via `yo/design`.
- `yo/lexicon` — Yahoo acronyms and term glossary (maintained by Seth Bertalotto)
- [Yahoo News Onboarding Hub](https://ouryahoo.atlassian.net/wiki/spaces/YNews/pages/517112541) — engineering-leaning sister doc, but useful for VPN/Yubikey/general setup
- [Yahoo News Engineering Team Cheatsheet](https://ouryahoo.atlassian.net/wiki/spaces/~712020173f278076bf4614b7175410fbb42120/pages/1680474207) — Ryan Kumsher's cross-squad cheatsheet mapping every News Group squad to GitHub repos, Jira projects, and Confluence pages.

---

## Troubleshooting

- **Anything fails to connect** → check VPN first (Cisco AnyConnect).
- **401 "User is not assigned to the client application"** on Atlassian or Yahoo OS MCP → you need `mcp-oauth-proxy-prod-users`. Request via `yo/iiq`, wait 1–2 hours after approval.
- **Figma MCP for Claude desktop isn't available** → the connector isn't approved yet at Yahoo; the ticket is in progress. Use the Figma MCP for Claude Code in the meantime.
- **SSO option doesn't show on claude.ai login** → make sure you entered your `@yahooinc.com` email *first* — SSO only appears after.
- **Stuck on something not covered here?** → ask in `#design-group-news` or your onboarding buddy.

---

## Yahoo shortcuts (`yo/...`) glossary

The `yo/` prefix is Yahoo's internal URL shortener. Drop any of these into a browser bar (on VPN) and it'll resolve.

| Shortcut | What it goes to |
|---|---|
| `yo/iiq` | IdentityIQ — request access to groups, software, and roles. Your main "request access" portal. |
| `yo/uds` | Universal Design System docs and setup guide |
| `yo/design` | Design Hub (designhub.figma.site) |
| `yo/chromatic-access` | Chromatic access request flow |
| `yo/zeta` | Zeta cloud interface (Newsletter squad) |
| `yo/RequestYubikey` | Request a Yubikey hardware security key |
| `yo/lexicon` | Yahoo acronyms and term glossary |

---

## Open items to track

*Verified against Confluence on May 21, 2026; team labels reorganized May 28, 2026 (Home / Community / News / Weather / Yahoo Everywhere / Games); freshness sweep + Linear MCP add May 28, 2026. Open items:*

- [ ] **Yahoo OS MCP** — still "In Analysis" per [STREAMLINE-784](https://ouryahoo.atlassian.net/browse/STREAMLINE-784) (last touched May 26; gateway-side config done, MoP/Athenz integration still open). Will be added to Phase 4 when it ships.
- [x] ~~**`ai-claude` group**~~ — confirmed still required alongside `ai-claude-premium` + `ai-claude-code` (Confluence SCM/1529446402, May 21).
- [x] ~~**Home App repo**~~ — confirmed: workspace inside `yahoo-news/next`; active prototype at `yahoo-news/homebot`.
- [ ] **Yahoo Everywhere repo and Figma assets** — what repo does the Yahoo Everywhere team work in (Phase 1)? Do they have any shared Figma directories worth listing (Phase 3)? Still no surface in Confluence; worth a direct ask to Justin.
- [ ] **Design-system ownership after the Home/News split** — Phase 3 currently lists News Design System + Yahoo News Components under Home, inherited from when "Core Experience" owned them. Confirm ownership now that Home and News are peer teams.
- [x] ~~**Slack channel names**~~ — confirmed: `#design-news` and `#design-crit-news` were renamed to `#design-group-news` and `#design-group-crit-news` (May 2026).
