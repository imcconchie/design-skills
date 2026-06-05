# The project template & week assembly

There is **one content template**: a single, self-contained slide that shows **one project**. The skill fills a fresh copy of it for each project a person worked on that week. This file is the ruleset.

(The deck still keeps a `divider` and a `closer` template to open and close each week — those are unchanged. The old multi-kind library — images-no-proto, images-with-proto, hero, text — is retired.)

## One slide per project

A person with three projects this week gets **three slides**, each built from the same template. Don't pack multiple projects onto one slide. If a week has one project, that's one slide.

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
- **Team is constant** ("Design Newsgroup"); only the **squad** varies per person, and it comes from `config.json`, not a per-run lookup.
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

**The label names *where the link goes*, not the word "prototype."** When a link is added, set the button text to lean on the host product:

| Link points to | Label |
|---|---|
| GitHub | `View in GitHub` |
| Figma | `View in Figma` |
| Google Doc | `View in Docs` |
| Google Slides | `View in Slides` |
| Google Sheet | `View in Sheets` |
| other host | `View in {Product}` — lean on the product name |

**`View Prototype`** is the exception: use it when the link is *more than a page* — an interactive prototype hosted somewhere (a product/deploy URL like a Vercel app) or a repo that runs as a clickable prototype. We may not need it yet, but it's logged here as the rule so it's ready when a real prototype link shows up.

**Styling:** the label stays **black (`#000000`)** and **underlined** — it must *not* flip to default link-blue. Set the link, the black color, and the underline all explicitly.

**To fill:** replace the placeholder text ("Prototype link") with the computed label using the in-place method (so the template's font/size carry over), then apply the link + black + underline over it. When there's no link, hide the button (delete its top-level group).

## Images — never fabricated

The gray block (`wu:image:1`) is a **placeholder, not an image**. Only a *real* visual replaces it, and only then is the gray block deleted. If no real image can be resolved, the gray block stays and we ask the person — we never auto-generate or drop a generic/stand-in image.

**Image sources, in priority order:**
1. **A direct image URL or Drive image file** (`.png`/`.jpg`, fetchable) — placeable immediately via the API, no browser needed.
2. **Figma frame export** or a **running prototype `preview_screenshot`** — uploaded to Drive, then placed.
3. **Chrome screenshot of a web page/doc** — *only when the Claude-in-Chrome extension is connected.*
4. **Otherwise → prompt the person to paste it in** (or hand over a URL / Drive file).

A connector can place an image only if the thing it points to **is an image file**. A connector that returns *content* (a repo page, a Doc, a Linear issue) can't produce a screenshot — that needs a renderer (Chrome) or a manual paste.

**Placing a real image:** `createImage` into the gray block's exact bounds (its `size` + `transform`), then `deleteObject` the gray block. (Image masking/rounded corners are a template-time concern; if the placeholder needs rounding, mask it once in the editor.)

## Preserve type styling when filling text

Clearing a text box (`deleteText` ALL) then typing **drops the box's formatting**. Use the **in-place method**: insert the new text at index 0, then delete the old trailing text (`deleteText` `FROM_START_INDEX` at `len(newText)`). The inserted text inherits the adjacent character's style — size, weight, font, color all carry over. This is the reliable way and avoids the inherited-bold trap.

## Week assembly — reverse chronological

Each week is a block: **`divider` → that week's project slides (everyone's) → `closer`.** Weeks run **newest-first**: a new week's block inserts right after the cover, pushing older weeks down.

## Slide IDs & not clobbering hand-edits

Per-project deterministic id: `wk_<week_key>_<firstname>_<project-slug>` (week_key = the Monday, for de-duping). Stamp each slide's speaker notes with `weekly-update:stamp:v1:<id>` + `wu:template kind=project`. On a re-run: unchanged → refresh; hand-edited → don't overwrite (ask on an interactive run, leave it on an unattended one); `locked` → skip.
