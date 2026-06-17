# [Insert name here]'s Newsgroup Design Onboarding

*Do not edit this doc: Source of truth is hosted in GitHub. Comments are welcome!*

*Partner doc: [News Group Design — AI tools & design environment](./ONBOARDING.md)*

---

# Business and Teams

The links below apply to everyone in News Group. Add squad-specific items as needed in each personalized doc.

## Strategy & context

Yahoo + News Group strategy at the company / business-unit level (relatively static, refreshed yearly).

- [Yahoo Business Strategies 2026](https://thestreet.ouryahoo.com/thestreet/business-strategy-videos) — central hub for Jim Lanzone's overall company strategy + each BU GM's strategy video, refreshed annually.
- [2026 Welcome to Yahoo Onboarding deck](https://docs.google.com/presentation/d/1eRckDkWk1Fg4rMQ67ScTxM9T8s6p3xQ4WM_0zyxgKvA) — COO-org onboarding deck: vision, north star, who's who in News leadership and across Yahoo.
- [Yahoo News All Hands January 2026](https://docs.google.com/presentation/d/1aTvLnxHW9ky9JKoaYMFfMTB5kZ_WNCbU2-NiYnQaFL4) — Kat Downs Mulder's 2026 OKRs + the five News initiatives (Distribution, Personalization, Contributors/Community, Video, Yahoo Layer).
- [News Group AMA May 4, 2026 recap](https://docs.google.com/document/d/1p90LhiRriZGnP4mTUdl703aTVmsDqrLmkxBnT695pEY) — explains the post-reorg three-zone structure (Yahoo Everywhere / Home / News).

## Glossaries and Hubs

Glossaries and design-related hubs across Yahoo. (Tool setup, design system docs, and MCP guides live in the [AI tools & design environment](./ONBOARDING.md) doc — not duplicated here.)

- [Yahoo Lexicon (yo/lexicon)](https://ouryahoo.atlassian.net/wiki/spaces/~5d794e6d8b0e290c45aa3424/pages/728203888) — Seth Bertalotto's master glossary of Yahoo acronyms, with links to canonical docs.
- [Yahoo Acronyms and Terms (Yahoo Encyclopedia, The Street)](https://thestreet.ouryahoo.com/thestreet/yahoo-acronyms-and-terms) — BOS-team encyclopedia with a submission form for new terms.
- [Navigating Yahoo Design](https://docs.google.com/document/d/17VkNKCEVRd5E4_4iOby94AGgziXcxRz7VN8WUGZFdEU) — Design Operations' meta-doc on how Central Design works, who sits where, weekly cadence, and key resources. Best single starting point.
- [Yahoo Design Hub (`yo/design`)](https://designhub.figma.site/) — Central Design's resources page: foundations, tokens, components, team org chart.
- [Yahoo Content Design Guidance (GitHub)](https://github.com/yahoo-central-design/yahoo-content-design-guidance) — Central Content Design's voice, tone, and writing guidance (Frank Marquardt's team).
- [Yahoo News UXR Hub](https://ouryahoo.atlassian.net/wiki/spaces/YNews/pages/951713818) — News UXR landing page (Kat O'Neill, Germaine Irwin, Melissa Ramon, Gloria Osardu); intake links and office hours.
- [The Knowledge Nest research library](https://yahoo.bloomfire.com/) — Yahoo's central research repository (request access via `yo/iwantknowledgenest`).
- [UX Research Insights (UXRCI on The Street)](https://thestreet.ouryahoo.com/thestreet/UXRCI) — cross-Yahoo UXR portal indexing research by product.

## News Group ecosystem & user journey

How the surfaces fit together (homepage, articles, hubs, newsletters, app, games, weather, community).

- [Q1 2026 UXR for App/Contributor Offsite](https://docs.google.com/presentation/d/1CqxyBpdEiVjDhc6d22PNqazLI8RZKx0hUifDbGOrI90) — cross-surface jobs-to-be-done view of how App, Homepage, and Articles relate.
- [2026 Distribution Initiatives — Design deck](https://docs.google.com/presentation/d/1HkI1Tpi1AC6G4gd2QZ5qqhWDB9raqdkVcm0SgLbm194) — best single deck on the distribution surface model (Homepage, NaaS, Ambient).
- [News Roadmap 2026 (yo/ynews-roadmap-tracker)](https://docs.google.com/spreadsheets/d/1LBuG1mST4WCchxGeTX5CGzRZlO283v_gd4lbzsJlzG4) — squad-by-squad roadmap tracker; cleanest view of who owns what.
- [Yahoo News Experiment Tracker](https://docs.google.com/spreadsheets/d/17EGAR1wPGyRFQx7lsgYdJp4YEQa7p1uUe85f3wUzOOk) — cross-surface experiment log.
- [Yahoo News Analytics Onboarding](https://ouryahoo.atlassian.net/wiki/spaces/YNews/pages/1228570630) — data-side view of what sits under News Group and how user-event data flows.

## Squad histories

A paragraph per squad on how it came to be and where it sits today.

### Home

While the Home squad is new as a named team, it inherits a long history as Core Experience — Yahoo's steward of yahoo.com, one of the company's most critical and most scrutinized surfaces. The homepage has historically driven roughly 52–54% of Yahoo's DAU and daily revenue, making it both the front door to the Yahoo ecosystem and a major distribution engine for everything downstream. Core Experience spent much of 2024–2025 navigating a significant redesign (internally called Rocket/Nebula), working through the tension between personalization, engagement, and the homepage's role as a utility surface — with the multimodal feed, Need-to-Know (NTK) section, and universal header all subjects of ongoing experimentation.

Home is now split into two distinctive squads:

/Home carries the current yahoo.com homepage forward, focused on evolving it from a passive news portal into what the team calls a "purposeful guide" — a surface that gives users a concrete reason to come back every day. That means three parallel bets: weaving AI contextual layers (Scout questions, editorial context, AI summaries) directly into the feed and article experience; deepening homepage utility so users can act on content without leaving — following stocks or teams, saving articles to a reading queue, getting a daily briefing drawn from news and their inbox; and converting more of Yahoo's large but lightly engaged audience into logged-in, habitual users through personalization that learns from their behavior across Yahoo's ecosystem.

The Home App is a newer, parallel effort: a mobile-first, AI-native experience codenamed Homebot, currently in active prototype and early research validation. Currently, the team had stood up real infrastructure, a working build in the `yahoo-news/homebot` repo, and was moving into its first rounds of user research — a fast-moving, small cross-functional build that's still defining its strategy as it goes.

#### Deeper dive

- [Nebula Diary Study Part 1](https://docs.google.com/presentation/d/1u_kwHFKFo5XU6QePBgk0M32LK9oy5-uPwWtrli1yQlE) — Homepage Jobs & Competitors diary study; foundational for any Home work.
- [Nebula Diary Study Part 2](https://docs.google.com/presentation/d/1FV4JUZMxH6tIVaFWyVLF0ckcJTt187ZpekAemyz4Tpk) — continuation of the Homepage diary study.

#### People you should know

**Owner**

- Stuart Kearney — VP, Home & Community

**Product**

- Abhi Gupta — Product Director
- Anna Scalamogna — Product Director, /Home

**Engineering**

- Chrystal Henke Ball — VP, Engineering
- Petro Verkhogliad — Backend Engineer (owns `yahoo-news/homebot` + scout infra)
- Tim Etler, Barry Walsh — Home App Engineers

**Design**

- Hugo Broche — Sr Principal Product Designer, /Home
- Ashleigh Kaneski — Sr Principal Product Designer, /Home

**User Research**

- *[Pill] — UX Researcher (Daily brief concept testing)*

**Content Design**

- *[Pill] — Sr Content Designer*

### Community

While the Community squad is new, Yahoo has a history of investing in expert and creator-driven content. Lightyear, Yahoo's creator content management system, provided a platform for creators to publish directly to Yahoo properties — onboarding 250+ creators between March 2024 and May 2026, generating 460M+ story views and approximately $2M in creator revenue. Those creators functioned much like the guides and subject matter experts at the center of Community's model: people with real expertise contributing content to Yahoo's ecosystem. That concept of structured, expert contribution is the thread that connects the two programs.

Community is building toward a model centered on expert perspective and informed commentary — not influencers or traditional content creators, but guides: people with real opinions and niche knowledge who help others understand what's happening in the world. The north star is guidance, not discovery. Where other platforms converge on infinite scroll and broadcast content, Community is anchored to Yahoo's core identity as a news and information layer — every piece of community activity tied to an article, a topic, a moment in the world. The squad is working across a three-tier contributor structure (Guides, Contributors, and general community members), with infrastructure investments in the Yahoo Community Platform (YCP) and One Profile laying the technical foundation for that experience to scale across Yahoo properties.

#### Deeper dive

*See also: Deeper dive on /Home*

#### People you should know

**Owner**

- Stuart Kearney — VP, Home & Community

**Product**

- Abhi Gupta — Sr Product Director
- *[Pill] — Product & Design Director*

**Engineering**

- Zeda Stone — Yahoo Community Platform
- Ben Pang — Principal Software Developer, Answers

**Design**

- Lisa Engler — Design Lead, Product Designer II

### News App

The Yahoo News App squad's story begins with the April 2024 acquisition of Artifact, an AI-driven news discovery app built by the co-founders of Instagram. The acquisition brought both a technology foundation and a product philosophy: that news consumption could be smarter, more personalized, and more trust-driven than what aggregators had built. The rebuilt app — codenamed Astronomer — launched on that stack, but inherited its technical debt along with its strengths.

By 2026, the strategic diagnosis had sharpened considerably. The app sits in a category where aggregation has hit a structural ceiling — news avoidance is at a record high, AI is eroding search referrals to publishers, and scale without loyalty has become the defining problem for every news platform. The squad's response is a pivot away from pure aggregation toward a "trusted insight network" — pairing premium journalism with credentialed expert voices and follow-based return behavior that gives users a concrete reason to come back specifically to Yahoo News.

To move faster on that vision, the squad launched a six-week agentic development pilot in Q2 2026: a near-greenfield rebuild of the app using modern AI-assisted workflows, migrating off the inherited Artifact backend onto Yahoo's current service layer. It's as much a bet on how the team works as it is on what they ship — with engineering, product, and design all shifting toward AI-assisted tooling and agent-friendly specs as the new baseline for how work gets done.

#### Deeper dive

#### People you should know

**Owners**

- Taj Corinaldi — VP of Product
- Chrystal Henke Ball — VP of Engineering
- *[Pill] — Sr Director of Design*

**Product**

- Matt Doyle — Product Director
- *[Pill] — Principal Product Manager*

**Engineering**

- Atom Raiff — Principal Software Developer
- Tiffany Jachja — Sr Engineering Manager

**Design**

- Jen — Sr Principal Product Designer

**User Research**

- *[Pill] — Sr Principal User Experience Researcher (App beta program)*

### News Web and More

News Web and More is a collection of surfaces and capabilities that collectively define what Yahoo News means beyond the homepage and the app. It spans the /News desktop experience, article and topic page infrastructure (the modular systems that power how stories are displayed and navigated across Yahoo properties), the Y100 trending topics product, Movies, Newsletter, and D2C subscriptions.

/News Section Front is Yahoo's core news browsing experience on web — the article pages, section fronts, and topic hubs that have been the backbone of Yahoo News traffic for years. The 2026 strategy here is focused on establishing /News as a more independent, editorially distinct vertical: deepening the AI layer across articles (Scout-powered cheatsheets, key takeaways, comment summaries), building out topic pages into living context hubs rather than simple aggregation endpoints, and layering in more editorial voice and human curation on top of algorithmic content. It's less a reinvention than a maturation — making an already high-traffic surface more valuable per visit.

Y100 / Trending — Yahoo's editorially supervised ranking of the top 100 trending storylines on the internet, updated every 15 minutes using a mix of news clustering, social signals, and Scout AI. It lives at [yahoo.com/trending](https://www.yahoo.com/trending) and feeds the trending module on the homepage.

Newsletter — a growing portfolio of first-party newsletters that represent a direct reader relationship outside the algorithm, and a hedge against search dependency as a distribution channel.

Movies — a data-driven rankings product in the Y100 family, surfacing the top films at the intersection of quality, buzz, and availability to help users decide what to watch next.

D2C Subscriptions — an upcoming direct-to-consumer paid subscription layer, in development as a way to build revenue and retention beyond advertising.

Article Modules, Topic FEs, and Enablement — the underlying infrastructure powering how content is displayed and navigated across Yahoo News surfaces, including the modular systems other squads build on.

#### Deeper dive

*See also: Deeper dive on /Home*

#### People you should know

**Owner**

- Taj Corinaldi — VP of Product
- Chrystal Henke Ball — VP of Engineering
- *[Pill] — Sr Director of Design*

**Product**

- Robin Kwong — Product Director, Y100 & Editorial Layer
- *[Pill] — Sr Manager, Business Strategy (Newsletter)*

**Engineering**

- *[Pill] — Engineering Director (pinged Charlie)*
- Andrew Gorman — NICE Tech Lead

**Editorial**

- Brooke Siegel — VP, Editorial
- Rosa Heyman — Sr Director, Editorial
- Morgan Whitaker — Sr Director, Programming & Optimization
- *[Pill] — Sr Director, Editorial design*

**Design**

- *[Pill] — Sr Product Designer, News*
- *[Pill] — Sr Product Designer, News*

### Weather

Yahoo Weather is one of Yahoo's longest-running consumer products, with roots going back to the original iOS app launch in 2013 — surviving multiple ownership transitions but spending much of the intervening years in maintenance mode. In 2025, a revitalized strategy came with a serious research investment — multiple foundational studies across app onboarding, core usage, and competitive landscape — that surfaced a consistent set of problems: radar and maps were slow and frustrating, ads were the top user complaint and were eroding trust, and the app lacked the customization and notification controls users expected from a modern weather product. The research also confirmed a genuine differentiator worth doubling down on: user photography, which users described as a beloved feature unlike anything the default Apple or Google weather apps offered.

That grounding shaped Atmosphere — a full relaunch of the web experience built as an independent Next.js app inside the News monorepo, described internally as "a startup inside Yahoo." The web relaunch shipped in early 2026, followed by a new iOS app that kicked off development in February 2026 and launched in Q2. The strategy going forward is to use photography, editorial weather content, and a creator layer to differentiate from the utility-only native apps, with a Weather Pro subscription as the monetization path beyond advertising. The long-range goal is 10M DAU by 2030, roughly 10x from where the product sits today.

#### Deeper dive

- *Yahoo Weather Editorial Strategy*
- *Weather UXR Notebook LM*

#### People you should know

**Owner**

- Mike Park — Head of Weather

**Product**

- Ariana Prew — Product Manager

**Engineering**

- *[Pill] — Sr Principal Software Developer (Backend Lead)*
- *[Pill] — Principal Software Developer (Frontend Lead)*

**Design**

- Cait Osbahr — Distinguished Designer
- Sara De Lira — Sr Product Designer

### Games

Yahoo Games has one of the deepest lineages in the Yahoo ecosystem — Solitaire, Spades, and Bingo were among Yahoo's earliest consumer products and built a loyal casual gaming audience that never fully went away. For years the product ran largely on that legacy, but 2025 marked a deliberate relaunch: Games was repositioned as a daily-habit driver sitting alongside Mail, Finance, and News as a core reason to return to Yahoo every day.

The 2025–2026 period has been defined by rapid content expansion across both first-party and licensed titles. A full web redesign shipped in 2025, followed by the launch of Yahoo IQ Trivia, licensed partnerships for Farm Merge Valley and Daily Sudoku Together, a high-profile collaboration with King to bring Candy Crush Crushable exclusively to Yahoo Games US, and the launch of Yahoo Solitaire Roadtrip and Yahoo Mini Crossword — the latter powered by Puzzmo infrastructure. The pace of releases is deliberate: content velocity is one of the core strategic bets, with a monthly cadence of new titles designed to keep the experience fresh and drive return behavior.

The longer-range strategy is platform-oriented — building the retention mechanics (streaks, leaderboards, clubs, achievements) that turn casual visitors into habitual players, and creating an infrastructure that can scale beyond what the team could build manually. The targets are ambitious: 10x DAU growth by end of 2026 and a $50M business by 2029.

#### Deeper dive

#### People you should know

**Owner**

- Andrew Pedersen — Head of Games

**Product**

- *[Pill] — Product Manager*
- *[Pill] — Product Manager*

**Engineering**

- *[Pill] — Sr Principal Software Developer*

**Design**

- *[Pill] — Design Lead, Sr Principal Product Designer*
- *[Pill] — Principal Product Designer, Games Platform*
- *[Pill] — Sr Product Designer, Discovery (Interim)*

### Yahoo Everywhere

Yahoo Everywhere has its roots in the Distribution and Business Development work that quietly underpinned Yahoo's reach for years — getting Yahoo content and products onto third-party surfaces like carrier partnerships, digital signage networks, hotel pre-check-in flows, and device distribution deals. It operated as a BD-and-partnerships function rather than a named product squad, focused on distribution scale rather than direct consumer experience.

The May 2026 reorg formalized and expanded that work into a full squad with a broader strategic mandate. Yahoo Everywhere now operates across three pillars: Strategic Gateways, positioning Yahoo as the default homepage experience for partner properties; Ecosystem Buildouts, embedding Yahoo product widgets into third-party sites as a Yahoo-as-a-Service model; and Ambient Screens, extending Yahoo's presence into non-traditional surfaces like gym TVs, automotive dashboards, and smart home devices. Together these represent a bet that Yahoo's value isn't limited to users who come to Yahoo directly — that the product can travel to wherever people already are.

The near-term goal is 2.5M DAUs from partnerships by end of 2026, making Yahoo Everywhere one of the more explicitly growth-oriented squads in the group.

#### Deeper dive

- [Yahoo Ext Distribution Template (pre-NDA deck)](https://docs.google.com/presentation/d/1MKYn-w7o2pqYuAyQ3Elg31CuGu6bNkfWna1dLYhw76c) — external pitch for Yahoo Everywhere / Strategic Gateway Partnerships.

#### People you should know

**Owner**

- Jen McGinnis — VP, Distribution and Growth Partnerships

**Business Strategy**

- Dave Merrell — Director, Business Strategy

**Engineering**

- *[Pill] — Sr Principal Software Developer*

**Design**

- Justin Vachon — Sr Product Designer

**User Research**

- *[Pill] — Sr Principal User Experience Researcher (Research Synthesis & Comscore Review)*

---

# Your focus and 90-day plan

## Design team expectations & rituals

How we work together as a team. These are the recurring touchpoints that keep us connected and moving forward — what each one is, when it happens, and how to show up. Your squad will also have its own ceremonies (standups, demos, planning); your design lead will walk you through those.

### Expectations

- **Engage with ideas before problems are fully defined.** Meet ideas where they are. Use AI to gather UXR, existing data, and other insights to add the user lens quickly, even when a brief isn't complete.
- **Generate alternatives at the speed of the conversation.** Build and share rough concepts fast. Prototypes are how we shape the direction, not just respond to it.
- **Bring a growth mindset to the work.** Explore approaches that reframe the problem, not just refine the current solution. Aim for breakthrough thinking alongside incremental improvement.
- **Maintain a high bar for visual craft.** Bring creative intention to every output. Push past the defaults — AI-generated or otherwise — to produce work that reflects genuine design thinking.
- **Show up proactively in team and cross-functional spaces.** Share work regularly, sign up for crit, and make thinking visible as it develops. Design should already be in the conversation, not pulled into it.
- **Invest in the tools as part of the job.** Actively use and develop fluency with AI tools, Claude Code, and connected workflows. Time spent learning the toolchain is time spent on the work.
- **Use tools to solve problems before asking for help.** Spend at least 15 minutes working through blockers with available tools before escalating. Treat the tools themselves as the first resource.
- **Prototype to test value, not to build for production.** Keep the focus on rapid validation over long-term builds. Move fast enough to learn before committing.
- **Reflect on and share what's working.** Actively notice where tools and new ways of working are creating real value — or aren't — and bring those observations back to the team.

### Our team rhythms

- **Monday — News Design Team Weekly (attend).** Our weekly team touchpoint. Come ready to share a quick update: what you're working on and what you're planning to bring to crit this week. Iain also covers News team announcements and broader Yahoo need-to-knows. Lives on the team FigJam board.
- **Tuesday — News Design Crit (attend weekly; share every 2–3 weeks).** Weekly critique for the entire News Design team. Show up consistently, and put your own work up roughly every two to three weeks using the sign-up sheet. Crit is a two-way street — giving thoughtful feedback matters as much as receiving it. The sign-up sheet and critique best-practices doc are on the invite.
- **Friday — Design AI Tools Office Hours (optional).** An informal working session to level up on tooling and move forward together. Optional — but if you come regularly, you should present as you would in critique: a problem you're stuck on to work through live, or a quick demo of something that worked. A place to both learn and make visible progress alongside the team.
- **Manager 1:1s (come with an agenda).** Your recurring 1:1 is primarily yours to lead. Come with an agenda every time. A good default: highlights, progress, any concerns or challenges, and open questions.

### Beyond our team

- **Thursday — Yahoo News Squads Demos (attend).** A cross-squad show-and-tell where teams share work in design and in development. This is not a critique session — it's the best single place to see what every other squad across News is building. Sign-up and past recordings live on the Confluence page.
- **News All Hands (attend or watch).** Roughly monthly. Kat Downs Mulder's OKRs and the five News initiatives. Attend live when you can; recordings are worth skimming if you miss one — most of the signal is in the first 30 minutes.
- **Central Design — Design Studio Office Hours (optional resource).** A weekly book-a-slot session with Central Design and UDS for specialized feedback on work in progress. Not an obligation — a resource to reach for when you want a second set of eyes from outside the team.
- **`#design-group-crit-news` (async).** Drop a screen anytime for quick asynchronous feedback between crits. A low-stakes way to keep work moving and stay visible to the team.

## Cross functional design team members

Alongside our product designers, the team works closely with specialists from Central Design across research, content design, design systems, and inclusive design. Research and content design are embedded directly in our squads — they sit with us, join squad rituals, and shape the work from the start. Design systems and inclusive design aren't embedded, but they share what they're working on in our Monday team meeting, so their work stays close.

**User Experience Research**

- *[Pill] — Principal User Experience Researcher*
- *[Pill] — User Experience Researcher (Contract)*

**Content design**

- *[Pill] — Sr Content Designer*

**Design Systems**

- *[Pill] — Product Designer, Design Systems*

**Inclusive design**

- *[Pill] — Sr User Experience Researcher*

## First 90 days plan

*A general framework for designers joining News Group. The team-specific context (current bets, in-flight work, people, links) lives in the per-squad descriptions above — pull from there to fill in the specifics for your area.*

### Days 1–30

### Outcomes

By the end of your first month, you will have:

- Set up your full design and AI toolkit, and feel comfortable working day-to-day in Figma, Claude, Claude Code, and your squad's repo
- Met the people you need to know (squad design lead, PM partner, eng lead, UXR partner, design leadership)
- Understood your squad's current strategic bet, in-flight work, and open design questions well enough to articulate them in your own words
- Familiarize yourself with user experience research at Yahoo; review:
  - Confluence — UXR hub
  - Knowledge Nest — UX research and customer insights
  - UXR roadmap — Kanban board of UXR requests and projects
  - UXR request form
- Sat in on (and ideally presented at, in small format) the weekly News Group Design Crit
- Picked up one contained piece of in-flight design work that you can deliver in your first quarter

### To-dos

Concrete actions to land those outcomes:

- [ ] Complete Phases 1–6 of the [News Group Design — AI tools & design environment](./ONBOARDING.md) doc end-to-end
- [ ] Schedule 30-minute 1:1s with each person in the "People you should know" list for your squad
- [ ] Read your squad's most recent strategy deck end-to-end
- [ ] Watch the last 3 News All Hands recordings — skim if needed; most signal is in the first 30 minutes of each
- [ ] Attend ongoing sessions of Tuesday News Group Design Crit (1–2pm ET / 10–11am PT)
- [ ] Identify a contained piece of in-flight work and confirm scope with your design lead
- [ ] Drop your first screen into `#design-group-crit-news` for async feedback
- [ ] Start a personal "open questions" resource or tool — refer to it in your weekly 1:1

### Days 31–60: Outcomes

By the end of your second month, you will have:

- Shipped (or be mid-ship on) a discrete piece of design that touches real users
- Presented your in-flight work at News Group Design Crit at least once
- Co-authored a written design brief or doc with your PM partner
- Identified 1–2 of your squad's open design questions that you want to own
- Built a working relationship with your UXR partner and run (or co-run) a small research check

### Days 61–90: Outcomes

By the end of your third month, you will:

- Own at least one open design question end-to-end (problem framing → exploration → decision → handoff)
- Have completed one full UXR cycle on something you designed (planning → study → synthesis → design change)
- Navigate Linear, Confluence, Figma, and your squad's repo without thinking about it
- Have pushed back on at least one design decision with a substantive, informed point of view
- Have a clear opinion on what you'd want to own next quarter, related to business goals

### Resources to pull from

- [Yahoo News Onboarding Hub](https://ouryahoo.atlassian.net/wiki/spaces/YNews/pages/517112541) — engineering-leaning master onboarding (VPN, Yubikey, Okta, Slack channels, recurring meetings).
- [News Design — AI tools & design environment](./ONBOARDING.md) — the design-side counterpart to the Onboarding Hub (the main file in this folder).
- [Yahoo News All Hands recordings folder](https://drive.google.com/drive/folders/1SfSH6Z409J9_8wECp47DEnhrlHfjp89B) — past All Hands; skim the last 3 months.
- [Yahoo News Engineering All Hands folder](https://drive.google.com/drive/u/0/folders/18MbVsGDoG4e7XzZfUBjntuAl1kO049W9) — eng-leaning All Hands; useful for engineering context.

---

*Maintained by Jasmine Christensen + Newsgroup Design. Last updated May 28, 2026.*
