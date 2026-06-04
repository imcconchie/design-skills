# Google Slides recipes

Concrete calls for writing into the shared deck. Find the actual tool IDs with `ToolSearch` (search `"slides presentations"` and `"drive files"`) — they're per-person MCP tools, so don't hardcode the IDs. Below, the tools are referred to by their short names: `slides.get`, `slides.batchUpdate`, `drive.copy`, `drive.create`, `drive.permissions.create`.

The Slides API model: a presentation is a list of pages (slides); each slide holds page elements (text boxes, images). You mutate everything through `slides.batchUpdate` with a `requests: [...]` array. Element/slide identity is by `objectId` — you choose these strings, which is what lets this skill find and replace a slide on a re-run.

**Brand approach:** the deck is created by **copying the official Yahoo template** (`config.brand_template_id`), not by creating a blank presentation. A copy inherits the template's masters, layouts, fonts (InterTight), and color theme — so every slide you add with the template's own layouts comes out on-brand for free. See [brand.md](brand.md) for the palette/typography you'd match if you ever style something by hand.

## 1. Create the deck (first run only — when config.deck_id is empty)

**Copy the template** rather than creating a blank deck:

```
drive.copy({ fileId: <config.brand_template_id>, name: <config.deck_title> })
```

Returns the new file's `id` — this is the `presentationId`. Write it back into `config.json` as `deck_id`, and set `deck_url` to `https://docs.google.com/presentation/d/<presentationId>/edit`.

**Strip the template down to a clean cover.** The official template ships with many instructional/example slides. Right after copying:
1. `slides.get({ presentationId })` and read `slides[]` and `layouts[]`.
2. Keep one cover/title slide; `deleteObject` the rest of the example slides so the deck starts empty apart from the cover.
3. Retitle the cover to `config.deck_title` (and optionally a subtitle like "Weekly updates for leadership"). The weekly sections and per-person slides get appended after it.

Then share it so the lead and team can open/edit:

```
drive.permissions.create({
  fileId: <presentationId>,
  role: "writer",
  type: "user",
  emailAddress: <config.lead_email>
})
```
Repeat for each address in `config.team_emails`. (If the team uses a Google Group or domain-wide sharing, one `type: "domain"` or group grant is simpler — use whatever the team prefers.)

Tell the person to commit `config.json` so teammates share this exact deck.

## 2. Read current structure

```
slides.get({ presentationId: <deck_id> })
```

From the response, collect:
- existing `slides[].objectId` and the title text on each — so you can tell whether a **week section** or **this person's slide** already exists, and
- the **template's layouts**: `layouts[].objectId` paired with `layoutProperties.displayName`. You'll reference these by `objectId` when creating slides so they inherit the brand styling.

### Pick layouts by name

Layout `objectId`s change when the template is copied, so match by **`displayName`** at runtime. The template's confirmed layouts (full list in [brand.md](brand.md)):
- **Weekly divider** → `Primary Title Slide  - small, purple`.
- **Person slide (default)** → `Content, Title and Text Content (2 Columns)` — title + bullets in one column + visual in the other.
- **Person slide, text only** → `Content, Title and Text Content`.
- **Avoid** anything named "DO NOT USE" and `TEMPLATE Asset Slide`.

Capture the chosen layout `objectId`s from `slides.get` before creating slides. If you can't confidently match a layout by name, fall back to a `Blank [Light]` layout and style text boxes per brand.md — but prefer the named layouts.

## 3. Week section slide (one per week)

Use a deterministic id: `section_<week_key with dashes>` → e.g. `section_2026_06_01`.

If it doesn't exist yet, create it from the template's section layout:

```
slides.batchUpdate({ presentationId, requests: [
  { createSlide: {
      objectId: "section_2026_06_01",
      slideLayoutReference: { layoutId: "<section layout objectId from slides.get>" }
  }}
]})
```

Then place the title text. A created slide's placeholder shapes come back from a follow-up `slides.get`; insert text into the title placeholder with `insertText`, or create a text box explicitly (see person-slide recipe). Title text: `Week of {Month D, YYYY}`.

Order matters: new weeks should read top-to-bottom newest-or-oldest per the team's preference. Default to appending new weeks at the end (chronological). `updateSlidesPosition` can reorder if needed.

## 4. Upsert a person's slide

Deterministic id: `wk_<week_key with dashes>_<firstname lowercased>` → e.g. `wk_2026_06_01_jasmine`.

**If it already exists** (person is re-running): delete it first, then recreate, so content is fully refreshed without duplicates:

```
slides.batchUpdate({ presentationId, requests: [
  { deleteObject: { objectId: "wk_2026_06_01_jasmine" } }
]})
```

**Create the slide** from the template's content/title layout so it inherits brand fonts and colors. If the layout's placeholders are awkward to target, you can still add your own text boxes on top (shown below). Prefer filling the layout's placeholders when they map cleanly to title/body.

**After creating, read the slide's placeholders** (`pages.get` with `fields=pageElements(objectId,shape(placeholder(type)))`) and fill TITLE + BODY by their objectIds. The "Content, Title and Text Content" layout also carries **two empty SUBTITLE placeholders and a SLIDE_NUMBER** — delete any placeholder you don't fill (`deleteObject`), or it shows "click to add text" in edit view. (Confirmed live 2026-06: TITLE, SLIDE_NUMBER, 2×SUBTITLE, BODY — fill TITLE+BODY, delete the two SUBTITLEs.)

```
slides.batchUpdate({ presentationId, requests: [
  { createSlide: { objectId: "wk_2026_06_01_jasmine",
                   slideLayoutReference: { layoutId: "<person-slide layout objectId>" } } },

  // Name + week heading
  { createShape: { objectId: "wk_2026_06_01_jasmine_title", shapeType: "TEXT_BOX",
      elementProperties: { pageObjectId: "wk_2026_06_01_jasmine",
        size: { width: {magnitude: 600, unit: "PT"}, height: {magnitude: 50, unit: "PT"} },
        transform: { scaleX:1, scaleY:1, translateX:40, translateY:30, unit:"PT" } } } },
  { insertText: { objectId: "wk_2026_06_01_jasmine_title",
      text: "Jasmine — Week of Jun 1" } },

  // Body: projects + bullets
  { createShape: { objectId: "wk_2026_06_01_jasmine_body", shapeType: "TEXT_BOX",
      elementProperties: { pageObjectId: "wk_2026_06_01_jasmine",
        size: { width: {magnitude: 420, unit: "PT"}, height: {magnitude: 300, unit: "PT"} },
        transform: { scaleX:1, scaleY:1, translateX:40, translateY:100, unit:"PT" } } } },
  { insertText: { objectId: "wk_2026_06_01_jasmine_body",
      text: "Community Notifications\n• Finalized 7 notification types\n• ...\n\nCommunity Prototype\n• ..." } }
]})
```

Optionally style the title bigger/bold with `updateTextStyle`. Keep styling minimal in v1 — content correctness matters more than pixel polish.

## 4b. Don't clobber hand-edits (stamp + compare)

People edit their own slide directly in the WIP deck, so a re-run must not silently overwrite their changes. Use the slide's **speaker notes** as a tamper-check:

- **When the skill writes a slide,** also write a stamp into its speaker notes (the notes page's shape), e.g. `weekly-update:stamp:v1:<short hash of the body text the skill inserted>`. Speaker notes don't show on the slide, so this is invisible in the read-out.
- **Lock flag.** When someone finalizes a slide early (PTO case), append `weekly-update:locked` to the same notes. A scheduled/unattended run that sees `locked` skips that person entirely. Locking is removed by re-running interactively and choosing to unlock.
- **On a re-run,** read the existing slide's body text and its stamp. Recompute the hash of the *current* body and compare to the stamped hash:
  - **Match** → the skill's own content is untouched; safe to delete + recreate with the refreshed draft (re-stamp it).
  - **Mismatch / no stamp** → someone hand-edited it (or it predates stamping). Do **not** overwrite on an unattended run. On an interactive run, show the diff and ask before replacing.

To read/write notes: `slides.get` with `fields=slides(objectId,slideProperties(notesPage(pageElements(shape(text)))))` gives the notes; write with `insertText`/`deleteText` targeting the notes shape's `objectId`.

## 5. Visuals

**Figma link** — add as text in the body (or its own text box). Make it a real hyperlink with `updateTextStyle` + `link: { url: <figma url> }` over the label's text range so it's clickable in the deck.

**Screenshot** — Slides can only insert an image from a URL its service can fetch, so a local `preview_screenshot` PNG must go through Drive first:

```
drive.create({ name: "wk_2026_06_01_jasmine.png", media: <png bytes/path>, mimeType: "image/png" })
drive.permissions.create({ fileId: <imgId>, role: "reader", type: "anyone" })   // link-readable
// image URL for Slides:
//   https://drive.google.com/uc?export=view&id=<imgId>
```

Then place it:

Canvas is 720 × 405 pt — keep everything inside that. Example placing the image in the right half:

```
slides.batchUpdate({ presentationId, requests: [
  { createImage: {
      url: "https://drive.google.com/uc?export=view&id=<imgId>",
      elementProperties: { pageObjectId: "wk_2026_06_01_jasmine",
        size: { width:{magnitude:300,unit:"PT"}, height:{magnitude:180,unit:"PT"} },
        transform: { scaleX:1, scaleY:1, translateX:390, translateY:110, unit:"PT" } } } }
]})
```

(Better: use the `Content, Title and Text Content (2 Columns)` layout and drop the image into its right-hand placeholder, so it's positioned and styled for you.)

If "anyone with link" sharing is restricted by the org, share the image with the same people as the deck instead (the Slides render may then require viewers to be signed in).

## Failure handling

- If `slides.get` shows the deck was deleted/renamed away, stop and tell the person — don't silently create a second deck.
- If a `createSlide` fails because the `objectId` already exists, you skipped the delete in step 4 — delete then retry.
- Always end by reporting the **deck URL** and exactly what was posted.
