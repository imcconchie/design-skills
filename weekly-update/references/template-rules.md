# The project template & week assembly

There is **one content template**: a single, self-contained slide that shows **one project**. The skill fills a fresh copy of it for each project a person worked on that week. This file is the ruleset.

(The deck also keeps **divider**, **squad-divider**, and **closer** templates that frame each week — see *Week assembly* and *Dividers* below. The old multi-kind content library — images-no-proto, images-with-proto, hero, text — is retired.)

## One slide per project

A person with three projects this week gets **three slides**, each built from the same template. Don't pack multiple projects onto one slide. If a week has one project, that's one slide.

**Don't go the other way either — don't bundle distinct workstreams into a single slide.** A shipped fix, a tool you set up, and a doc you wrote are three slides even when the week was light or they share a loose theme; resist the urge to fold them into one "general tooling" slide. When two threads might be one project or two, **default to splitting** — a short honest slide beats a padded bundle, and the Confirm step is where the person merges any over-splits. Most weeks land at **one to three** slides.

**Hard cap of three slides per person.** The whole team rolls into one deck, so one person never gets more than **three** project slides. If more than three projects survive the split, rank by impact (produced work + cross-source corroboration, not time) and keep the top three; surface the rest at Confirm so the person can swap, never bundle them in to dodge the cap. Full rule in [SKILL.md → Phase 2](../SKILL.md#phase-2-draft--one-slide-per-project-links-first).

Decide the projects from the gather (see [gathering.md](gathering.md)), strongest first.

## The template — `kind=project`

The template carries `wu:template kind=project` in its speaker notes. Select it by that tag, never by slide position. Its fillable slots, by alt-text tag:

| Tag | Slot | Fill from |
|---|---|---|
| `wu:squad` | "[Squad] Updates" header | the person's `squad` in `config.json` |
| `wu:week` | the date | the **Friday** of the week, formatted **`MMM D, YYYY`** (e.g. `Jun 5, 2026`) |
| `wu:project` | project title | the project name (inferred from the gather) |
| `wu:body` | written update | a plain-language paragraph of what moved on that project |
| `wu:image:1` | the image | a real visual — see **Images** below. **Never fabricated.** |
| `wu:proto-link` | "Prototype link" button | the project's prototype/other link — see **Prototype link** below |
| `wu:name` | designer name | the person's **First Last** |

Notes:
- **Team is constant** ("Newsgroup Design"); only the **squad** varies per person, and it comes from `config.json`, not a per-run lookup.
- The slide also has an **auto page-number** placeholder — leave it; it renumbers itself by position.
- The `wu:proto-link` tag sits on the **text leaf inside a nested button group** (`group → group → [pill, text]`). To set the link, target that text element. To hide the button, delete the **top-level group**.

## Header on every slide

`wu:squad` + `wu:name` + `wu:week`. Squad from config, name as First Last, week as the Friday date in `MMM D, YYYY`.

## Filling a copy

1. Duplicate the `kind=project` template (`duplicateObject`), once per project.
2. Find slots by alt-text tag (tags survive duplication).
3. **Text** (`wu:squad`, `wu:week`, `wu:project`, `wu:body`, `wu:name`): use the **in-place fill** (below) so styling is preserved.
4. **Image** (`wu:image:1`): only if a real visual is resolved — place it, then **delete the gray placeholder block**. If none, leave the gray block and the slide carries no image. Never drop a stand-in.
5. **Prototype link** (`wu:proto-link`): set the URL on the button text, keep the button when there's a link, hide it only when there genuinely isn't one.
6. Stamp the speaker notes and move the slide into the right week block.

## Links first, images downstream

The prototype/other link is one of the most valuable parts of a slide, and a link is often the *route* to an image. So resolve links before images:

1. **Auto-detect during the gather.** While reviewing the MCP sources (sessions, Linear, Figma, Slack, Drive), watch for **obvious project links** — a Figma prototype, a Vercel/deploy URL, a PR. When one is clearly the project's prototype, **wire it into `wu:proto-link` automatically.** Don't make the person hand over what the review already surfaced.
2. **Ask for links first** at the confirm step, for anything not auto-found: "Any prototype or other link for this project?" — because a link often unlocks the image.
3. **Then resolve the image, preferring to derive it from a link** (a Figma file → export a frame; a live prototype → screenshot it) before asking the person for one.
4. **Check both slots on every slide.** Image and prototype link are both actively sought; either may end up empty, but neither is skipped.

## Prototype link — label & styling

**The label is a fixed *category*, never the description.** The button text names *what kind of thing the link is* — never the project title, the page's own title, or a sentence about it. This keeps the label **stable**: the same kind of link always reads the same way across every slide and every re-run, so a slide's link text doesn't drift when the underlying work changes.

**Never type an arrow into the label.** The button already contains an arrow icon, so a label ending in `→` renders a double arrow. The text is words only. Pick it from this fixed set — check the top rows first (they win over the host-based rows when they apply):

| Link is | Label |
|---|---|
| an interactive prototype — a product/deploy URL (e.g. a Vercel app), or a repo that runs as a clickable prototype | `Prototype` |
| a readout — a presentation or readout deck/doc for the project | `Readout` |
| a Figma file | `View in Figma` |
| a GitHub repo/PR | `View in GitHub` |
| Google Slides | `View in Slides` |
| a Google Doc | `View in Docs` |
| a Google Sheet | `View in Sheets` |
| any other host | `View in {Product}` — lean on the product name |

`Prototype` and `Readout` describe *what the link is* and take precedence over the host rows: a readout that happens to live in Google Slides is `Readout`, not `View in Slides`. Fall to the host-based `View in {Product}` only when the link is a plain artifact with no more specific category.

**Styling — always the same:** the label stays **black (`#000000`)**, **underlined**, and **11 pt**. It must *not* flip to default link-blue or resize. Adding the link resets the run's size and color, so set the link, the black color, the underline, **and the 11 pt size** all explicitly in the same style call, across the full run of the text (the ` →` too) — and name every one in the `fields` mask or the omitted ones revert.

**To fill:** replace the placeholder text ("Prototype link") with the computed category label using the in-place method (so the template's font carries over), then apply the link + black + underline + 11 pt over the whole label. When there's no link, hide the button (delete its top-level group).

**Hand-pasted links go blue — always repair them.** When someone adds a link in Google Slides directly instead of handing it to Claude, Slides applies its own styling and the label turns **blue** (and often reads like "Figma link" instead of the category). So:

- **Tell people to give links to Claude**, not to paste them into the deck: *"Send me the link and I'll label and style it; pasting it into the slide yourself turns it blue."* That's the only way the category label and styling get applied automatically.
- **Whenever the skill touches a slide, re-assert the styling** on the `wu:proto-link` run — black, underlined, 11 pt — even if the person hand-edited it. Colour and size are **formatting, not content**, so this is not clobbering a hand-edit; a blue link is always wrong and always safe to fix.
- **Leave hand-written label *wording* alone** unless the slide is being rewritten anyway. If someone typed "Figma link", fix the colour but keep their words; the hand-edit protection still governs text.

## Images — never fabricated

The gray block (`wu:image:1`) is a **placeholder, not an image**. Only a *real* visual replaces it, and only then is the gray block deleted. If no real image can be resolved, the gray block stays and we ask the person — we never auto-generate or drop a generic/stand-in image.

**Image sources, in priority order:**
1. **A direct image URL or Drive image file** (`.png`/`.jpg`, fetchable) — placeable immediately via the API, no browser needed.
2. **Figma frame export** or a **running prototype `preview_screenshot`** — uploaded to Drive, then placed.
3. **Chrome screenshot of a web page/doc** — *only when the Claude-in-Chrome extension is connected.*
4. **Otherwise → prompt the person to paste it in** (or hand over a URL / Drive file).

A connector can place an image only if the thing it points to **is an image file**. A connector that returns *content* (a repo page, a Doc, a Linear issue) can't produce a screenshot — that needs a renderer (Chrome) or a manual paste.

**What auto-places today vs. what's manual** (the honest state, so expectations are right):

| Source | Auto-place? | Why / what's needed |
|---|---|---|
| A direct **image URL** or a **Drive image file** (`.png`/`.jpg`) | ✅ Yes | The API fetches it straight into the slide — no browser, no plugin. This is the *only* fully hands-off path. |
| A **running local prototype** | ⚠️ Sometimes | `preview_screenshot` → upload to Drive → place. Works only when the prototype is actually running in this session. |
| A **Figma frame, linked with a `node-id`** (explicit frame) | ✅ Yes | The link carries the file key + frame id, so the **official Figma MCP export** (`download_assets`/`get_screenshot`) renders that node to a PNG from the cloud — no Desktop Bridge needed, survives an unattended run. Rehost to Drive, then place. Recipe in slides-recipes §5. |
| A **Figma file link with no `node-id`** (frame not explicit) | ❌ Ask, never guess | We don't know *which* artboard is the week's work. Interactive: prompt for the frame (click it, paste the link). Unattended: leave the placeholder + attach the file link. |
| A **web page, Google Doc/Slide, GitHub, Linear/Jira** | ❌ Manual | These return *content*, not an image. A screenshot needs the **Claude-in-Chrome** extension connected; without it, the person pastes one in. |
| A **chat-pasted screenshot** | ❌ Manual step | The API can't read an image pasted into chat — it has to reach Drive or a URL first, so the person drops it into the slide (or hands over a Drive file / URL). |

**Practical takeaway / workarounds:** two paths auto-place reliably — **a real image file the API can reach** (Drive image or public URL), and **a Figma link that points at a specific frame** (the `node-id` in the URL lets the official Figma export render it cloud-side, even unattended). So the highest-leverage habit is to **link the actual frame** (in Slack, a session, or the capture spot) rather than the bare file — an explicit frame becomes an automatic image. A bare Figma file link can't be auto-imaged (we ask which frame, never guess); connecting **Claude-in-Chrome** unlocks web/Doc/GitHub screenshots; everything else falls to the Confirm-step prompt, and the slide keeps its gray placeholder rather than a stand-in.

**Placing a real image:** `createImage` into the gray block's exact bounds (its `size` + `transform`), then `deleteObject` the gray block. (Image masking/rounded corners are a template-time concern; if the placeholder needs rounding, mask it once in the editor.)

## Preserve type styling when filling text

Clearing a text box (`deleteText` ALL) then typing **drops the box's formatting**. Use the **in-place method**: insert the new text at index 0, then delete the old trailing text (`deleteText` `FROM_START_INDEX` at `len(newText)`). The inserted text inherits the adjacent character's style — size, weight, font, color all carry over. This is the reliable way and avoids the inherited-bold trap.

## Week assembly — reverse chronological, grouped by squad

Each week is a block, and within it project slides are **grouped by squad**, with the **Newsgroup Leads** section always last:

```
divider                  (kind=divider — opens the week)
  squad-divider          (kind=squad-divider — e.g. "Weather")
    project slide
    project slide
  squad-divider          (e.g. "Home")
    project slide
  …
  squad-divider          ("Newsgroup Leads" — ALWAYS LAST)
    project slide
closer                   (kind=closer — ends the week)
```

Weeks run **newest-first**: a new week's block inserts right after the cover, pushing older weeks down. Within a week, each squad that has updates gets one squad-divider followed by that squad's project slides (one per project per person). **Order the regular squads first, then put the "Newsgroup Leads" section last (the managers — `squad: "Newsgroup Leads"` in config), right before the closer.**

## Dividers

Two framing templates, duplicated and filled like the project template (find slots by alt-text tag; fill text in place):

**Week divider — `kind=divider`** opens each week.

| Tag | Slot | Fill from |
|---|---|---|
| `wu:week` | the date | the **Friday**, `MMM D, YYYY` — same format as every slide, **no "Week of"** |
| `wu:team` | "Newsgroup Design" | constant |

The week date appears in more than one spot on this template; fill **every** element tagged `wu:week` so none goes stale.

**Squad divider — `kind=squad-divider`** opens each squad's section within the week.

| Tag | Slot | Fill from |
|---|---|---|
| `wu:squad` | squad name | the squad (e.g. "Weather") |
| `wu:members` | the squad's people | **auto-filled from `config.json`** — every member whose `squad` matches, as **First Last**, joined with `&` (two) or commas + `&` (more) |
| `wu:week` | the date | the Friday, `MMM D, YYYY` |
| `wu:team` | "Newsgroup Design" | constant |

The squad divider names the *whole* squad, but each person still gets their **own** project slides — and a project slide's `wu:name` shows only **that one author** (First Last), never the pair. The **managers/leads** carry `squad: "Newsgroup Leads"` in config — their section uses that name (distinct from the "Newsgroup Design" team) and always sorts **last** in the week.

**`wu:members` is a standalone text line — one fixed size for every squad.** The background pill was removed; members is a plain text element the designer has placed (currently right-aligned at bottom-right). Because it's free text in a wide box (not a fixed-width pill), a long pair like "Iain McConchie & Jasmine Christensen" extends along the line instead of wrapping — so a single **consistent font size** (~8 pt) works for every squad, short or long. The skill fills the names at that one fixed size set on the template; it does **not** vary size per squad.

## Slide IDs & not clobbering hand-edits

Deterministic ids (week_key = the Monday, for de-duping):
- project slide → `wk_<week_key>_<firstname>_<project-slug>`
- week divider → `divider_<week_key>`
- squad divider → `squaddiv_<week_key>_<squad-slug>`

Stamp each slide's speaker notes with `weekly-update:stamp:v1:<id>` + its `wu:template kind=…`. On a re-run: unchanged → refresh; hand-edited → don't overwrite (ask on an interactive run, leave it on an unattended one); `locked` → skip.
