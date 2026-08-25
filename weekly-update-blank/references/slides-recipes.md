# Google Slides recipes

Concrete calls for writing into the shared deck. Find the actual tool IDs with `ToolSearch` (search `"slides presentations"` and `"drive files"`) — they're per-person MCP tools, so don't hardcode the IDs. Below, the tools are referred to by their short names: `slides.get` (whole presentation, takes a `fields` mask), `slides.pages.get` (a **single** page by `objectId`, also takes a `fields` mask — search `"slides presentations pages"`), `slides.batchUpdate`, `drive.copy`, `drive.create`, `drive.permissions.create`.

The Slides API model: a presentation is a list of pages (slides); each slide holds page elements (text boxes, images). You mutate everything through `slides.batchUpdate` with a `requests: [...]` array. Element/slide identity is by `objectId` — you choose these strings, which is what lets this skill find and replace a slide on a re-run.

**Brand approach:** the deck is created by **copying the org starter deck** (`config.starter_deck_id`) — never a blank presentation, and never the raw brand template (which lacks the slide-template library). The starter derives from the official Yahoo template, so a copy inherits its masters, layouts, fonts (InterTight), and color theme — every slide you add comes out on-brand for free. See [brand.md](brand.md) for the palette/typography you'd match if you ever style something by hand.

## 1. Create the deck (setup only — when config.deck_id is empty; see SKILL.md Phase 0)

**Copy the STARTER deck** (`config.starter_deck_id`), never the raw brand template and never a blank deck. The starter carries the brand (masters, layouts, InterTight) *and* the skill's slide-template library — the "Templates — do not present" section — which the skill cannot build slides without. The deck's **name comes from the roster**: `deck_title` defaults to `"<team_title> — Weekly Updates"` (confirmed by the lead in Phase 0), and is passed at copy time:

```
drive.copy({ fileId: <config.starter_deck_id>, name: <config.deck_title> })
```

Returns the new file's `id` — this is the `presentationId`. Write it back into `config.json` as `deck_id`, and set `deck_url` to `https://docs.google.com/presentation/d/<presentationId>/edit`.

**Do NOT strip anything.** The starter is already clean — a cover plus the template library. In particular, never delete slides from the "Templates — do not present" section; that's the machinery. The only content edit: **retitle the cover** to `config.deck_title` (in-place fill; optionally a subtitle like "Weekly updates for leadership"). The weekly sections and per-person slides get appended after it.

**Build the `deck_map` now** while the deck is a handful of slides — the full read is trivially cheap at this size (see §2's map-building fallback; `drive.copy` preserves the starter's object ids).

Then share it so the lead and team can open/edit:

```
drive.permissions.create({
  fileId: <presentationId>,
  role: "writer",
  type: "user",
  emailAddress: <config.lead_email>
})
```
Repeat for each member email in `config.members`. (If the team uses a Google Group or domain-wide sharing, one `type: "domain"` or group grant is simpler — use whatever the team prefers.)

Tell the lead to commit `config.json` so teammates share this exact deck.

## 2. Read current structure — cheaply, and without scaling with the deck

The deck only grows: every week × every person × every project stays in it forever. So **never read the whole presentation on a normal run.** A bare `slides.get` returns every element, text run, and speaker note on every slide — hundreds of KB once the archive builds up, which is exactly the payload you don't want to pull just to add one slide to the top. Instead, read in three cheap tiers. Almost everything you need is either **static** (the templates never change) or **already encoded in the deterministic slide IDs** (see §4/§4b/template-rules.md).

### Tier 1 — static structure from the cached `deck_map` (zero reads)

The four template slides, their tagged slot element IDs, and the layout IDs are stable for the life of the deck. They live in `config.deck_map` (see [config.json](../config.json) and its `deck_map_note`). On a normal run, read them straight from config — you do **not** need to touch the deck to know which slide to duplicate or which element IDs to fill.

**Build/refresh the map when it's missing or stale.** If `deck_map.templates.project.slide_id` is null, or `deck_map.built_for_deck_id` ≠ `config.deck_id` (the deck was rebuilt), do the **one-time full read** below to resolve everything, write it into `deck_map`, set `built_for_deck_id = deck_id`, and tell the person to commit `config.json`. This is the *only* path that reads the whole deck, and it runs once per deck — not once per update.

<details><summary>One-time full read to build the map (the old every-run read, now rare)</summary>

Use a `fields` mask so even this read stays lean:

```
fields=slides(objectId,
  slideProperties(notesPage(pageElements(objectId,shape(text(textElements(textRun(content))))))),
  pageElements(objectId,description,
    shape(text(textElements(textRun(content)))),
    elementGroup(children(objectId,description,
      elementGroup(children(objectId,description,shape(text(textElements(textRun(content))))))))))
```

Find the templates by the **"Templates — do not present" section**, not by the note tag. The four library templates live as the slides in that section (its divider's id is in `deck_map.templates_section_divider_id`, e.g. `templates_divider`); take the one slide of each `kind` (`divider`, `squad-divider`, `project`, `closer`) that sits there. **Do not** identify templates by the `wu:template kind=…` note alone — duplicated content slides *inherit* that tag, so ~every posted slide carries it too; the section is the reliable discriminator.

For each template record: the slide's `objectId`; each tagged slot's element `objectId` (`description` = `wu:squad`, `wu:body`, …). Note the **divider has two `wu:week` elements** — store both (an array). For the project template also record the **proto-link text leaf** (`wu:proto-link`) and its **top-level group** `objectId` (`wu:proto-link:group` — the outermost of the nested `group → group → [pill, text]`, the thing you delete to hide the button) and the gray `wu:image:1` block. Also read `layouts[]` and record the cover/title layout `objectId` by `displayName`. Store all of it in `deck_map`, set `built_for_deck_id = deck_id`. (Tip: count your parens — the API rejects an unbalanced field mask.)
</details>

### Tier 2 — the deck index: object IDs only (one tiny read)

To know **what already exists and where to insert**, you don't need content — you need the ordered list of slide IDs, because the skill names every slide deterministically (`divider_<week_key>`, `squaddiv_<week_key>_<squad>`, `wk_<week_key>_<firstname>_<project-slug>` — see §4/§4b):

```
slides.get({ presentationId: <deck_id>, fields: "slides(objectId)" })
```

This returns just an array of ID strings — a few KB even at hundreds of slides, regardless of how big the deck has grown. From it alone you can tell:
- whether **this week's block** exists yet (`divider_<week_key>` present?),
- which **squad dividers** for this week exist,
- whether **this person's project slide(s)** already exist, and
- the **exact position** to insert (the array order gives you the index for `updateSlidesPosition` — the current week is always at the top, right after the cover).

No text, no notes, no element trees. This is the read that replaces the giant one.

### Tier 3 — single-page reads, only when you must (usually 0–3)

The one thing IDs don't tell you is a slide's **stamp/body**, needed for the hand-edit check (§4b) — and only for a slide that *already exists* and you're about to refresh. Read just that page:

```
slides.pages.get({ presentationId: <deck_id>, pageObjectId: "wk_2026_06_01_jane_proj1",
  fields: "slideProperties(notesPage(pageElements(objectId,shape(text(textElements(textRun(content))))))),pageElements(objectId,description,shape(text(textElements(textRun(content)))))" })
```

One page, not the deck. Do this only for the current person's own existing slides (typically one to three). A brand-new slide needs no Tier-3 read at all.

### Picking layouts by name (map-building time only)

Layout `objectId`s change when the template is copied, so when you build the `deck_map` (Tier 1) match layouts by **`displayName`** and cache the IDs. Content, divider, squad-divider, and closer slides are **filled copies of the templates** (§3/§4), not built from a layout — so the only layout you normally need cached is:
- **Cover / one-off title slides** → `Primary Title Slide  - small, purple`.
- **Avoid** anything named "DO NOT USE" and `TEMPLATE Asset Slide`.

If you can't confidently match the cover layout by name, fall back to a `Blank [Light]` layout and style text per brand.md — but prefer the named layout. (Full layout list in [brand.md](brand.md).)

## 3. Week block — pre-generate the scaffold once, then everyone fills it

Each week is a block, **grouped by squad**: `divider → (squad-divider → that squad's project slides) per squad → closer`. The divider, squad-divider, and closer are existing **templates** in the library (tagged `wu:template kind=divider` / `kind=squad-divider` / `kind=closer`) — duplicate them, don't build from a layout. Their slide IDs and slot element IDs come from `config.deck_map.templates` (§2 Tier 1), not a fresh read.

**Why a scaffold.** When many people run at once (the Friday rush), the biggest source of a scrambled deck is *several runs each trying to create the week divider and squad dividers at the same time* — you get duplicate dividers, half-built sections, and slides in the wrong place. Fix it by separating **opening the week** (create the whole frame, once) from **filling it** (each person adds only their own project slides into an already-existing section). See [SKILL.md → Scheduling](../SKILL.md#scheduling-and-running-early) for when the scaffold runs (a 10:00-PT-Friday scaffold pass, plus lazy creation as a fallback).

**Opening the week (the scaffold) — build the full frame, idempotently:**
1. Duplicate the **`divider`** template (id `divider_<week_key>`); in-place fill `wu:week` with the **Friday date** (`MMM D, YYYY`, no "Week of") and `wu:team`. Fill **every** element tagged `wu:week` — the week divider carries the date in more than one spot.
2. **One squad-divider per squad in `config.squad_order` that has ≥1 member** (not just squads with updates yet — pre-build every section so nobody has to create one mid-rush, and so a newly added squad always gets its own divider instead of a person landing under the wrong one). Duplicate the **`squad-divider`** template (id `squaddiv_<week_key>_<squad-slug>`); fill `wu:squad`, `wu:week`, `wu:team`, and `wu:members` — the latter **from `config.json`**: every member whose `squad` matches, as `First Last`, joined with `&` (or commas + `&` for 3+). Order them by `config.squad_order`, with the **leads squad** (`config.leads_squad_name`) **last**.
3. Duplicate the **`closer`** (id `closer_<week_key>`) to sit at the end of the block.

Weeks run **newest-first**: insert the block right after the cover. Use `updateSlidesPosition` to order `divider → [squad-divider …] → closer`.

**Idempotent + safe under concurrency.** Everything here keys off deterministic ids, so opening the week is safe to attempt more than once:
- **Before creating any scaffold slide, check the Tier-2 index (§2).** If `divider_<week_key>` already exists, the week is already open — **skip the scaffold entirely** and go straight to filling (§4).
- If two runs race and one's `duplicateObject` fails because an id already exists, treat that as "someone else opened the week" — re-read the index and proceed to fill. Don't create a second divider.
- Create empty squad sections up front; a squad with no updates this week just shows an empty section (the lead prunes in the curation pass, or an end-of-week cleanup can drop sections with zero project slides). That's the intended trade-off for a stable, race-free frame.

## 4. Fill a project slide (duplicate the template)

There's **one content template**, tagged `wu:template kind=project`. Its slide ID and slot element IDs come from `config.deck_map.templates.project` (§2 Tier 1) — no read to locate it. Duplicate it **once per project**.

Per-project deterministic id: `wk_<week_key>_<firstname>_<project-slug>` → e.g. `wk_2026_06_01_jane_widget-redesign`. **If it already exists** (from the Tier-2 index): delete first, then recreate — subject to the hand-edit check in 4b.

**Duplicate, remapping the slots you'll fill** (object ids must be ≥ 5 chars). The `objectId` and the source slot ids on the left come straight from the `deck_map`; the new ids on the right are **deterministic** — prefix each with the new slide's id (e.g. `<slide_id>_squad`) so you never have to read the copy back to find its slots:

```
slides.batchUpdate({ presentationId, requests: [
  { duplicateObject: { objectId: "<deck_map project.slide_id>", objectIds: {
      "<deck_map project.slide_id>":         "wk_2026_06_01_jane_proj1",
      "<deck_map project.slots['wu:squad']>":   "wk_2026_06_01_jane_proj1_squad",
      "<deck_map project.slots['wu:week']>":    "wk_2026_06_01_jane_proj1_week",
      "<deck_map project.slots['wu:project']>": "wk_2026_06_01_jane_proj1_project",
      "<deck_map project.slots['wu:body']>":    "wk_2026_06_01_jane_proj1_body",
      "<deck_map project.slots['wu:name']>":    "wk_2026_06_01_jane_proj1_name" } } }
]})
```

(Remap the `wu:image:1`, `wu:proto-link`, and `wu:proto-link:group` slots the same way when you need them in §5.)

`duplicateObject` inserts each copy **right after the source**, so several copies land in reverse order. For `updateSlidesPosition`, either list slides in their **current** presentation order, or move them **one at a time** into the week block.

**Filling is the only thing a per-person run does to the frame — it never creates or moves dividers.** Place your project slides **into your own squad's existing section**, positioned right after `squaddiv_<week_key>_<your-squad>` (or after the last project slide already in that section). This is what keeps simultaneous runs from scrambling the deck:
- **Re-read the tiny Tier-2 index (§2) immediately before the `updateSlidesPosition` call**, not just at the start — so the insertion index reflects any slides other people added while you were drafting.
- **Only ever touch slides whose id starts with your `wk_<week_key>_<firstname>_`.** Never reorder or delete another person's slide or any divider.
- Runs for **different squads** never collide (separate sections); two people in the **same** squad posting at the same instant is the only real contention, and it's bounded to a few people — worst case a slide lands adjacent to a sibling and the lead nudges it. Don't try to lock; keep each run's writes small and scoped to its own ids.

**Fill text in place** so the template's styling (size/weight/font/color) is inherited — never `deleteText` ALL then retype (that drops inherited bold). For each text slot, insert at index 0, then delete the old trailing text:

```
{ insertText: { objectId: "wk_2026_06_01_jane_proj1_squad", insertionIndex: 0, text: "<config.team_title>" } },
{ deleteText:  { objectId: "wk_2026_06_01_jane_proj1_squad", textRange: { type: "FROM_START_INDEX", startIndex: <length of the inserted text> } } }
```

(`startIndex` = length of the new text; this drops the old text + its trailing newline, leaving yours.) Do the same for `wu:week` (Friday date, `MMM D, YYYY`), `wu:project`, `wu:body`, `wu:name`. Leave the auto page-number placeholder alone. Then handle the image + prototype link (§5) and stamp the notes (§4b).

## 4b. Don't clobber hand-edits (stamp + compare)

People edit their own slide directly in the WIP deck, so a re-run must not silently overwrite their changes. Use the slide's **speaker notes** as a tamper-check:

- **When the skill writes a slide, REPLACE its speaker notes with the stamp — don't append.** A duplicated copy inherits the template's `wu:template kind=…` note, so if you only append, the content slide keeps masquerading as a template and breaks template-discovery (this is exactly why the deck currently has ~40 content slides carrying `wu:template`). Overwrite the notes text so the only thing left is the stamp, and carry the kind *inside the stamp*: `weekly-update:stamp:v1:kind=<kind>:<short hash of the body text the skill inserted>`. That keeps the bare `wu:template kind=…` marker exclusive to the real library templates, and guarantees every skill-written slide is stamped. Speaker notes don't show on the slide, so this is invisible in the read-out.
- **Lock flag.** When someone finalizes a slide early (PTO case), append `weekly-update:locked` to the same notes. A scheduled/unattended run that sees `locked` skips that person entirely. Locking is removed by re-running interactively and choosing to unlock.
- **On a re-run,** read the existing slide's body text and its stamp. Recompute the hash of the *current* body and compare to the stamped hash:
  - **Match** → the skill's own content is untouched; safe to delete + recreate with the refreshed draft (re-stamp it).
  - **Mismatch / no stamp** → someone hand-edited it (or it predates stamping). Do **not** overwrite on an unattended run. On an interactive run, show the diff and ask before replacing.

To read notes for the check, use the **single-page** read (§2 Tier 3) on that one slide — `slides.pages.get({ presentationId, pageObjectId: "<slide id>", fields: "slideProperties(notesPage(pageElements(objectId,shape(text(textElements(textRun(content)))))))" })` — never a whole-deck `slides.get`. Write with `insertText`/`deleteText` targeting the notes shape's `objectId`.

## 5. Image and prototype link

**Image — only a real one, and then delete the gray block.** The `wu:image:1` slot is a gray placeholder rectangle. Place an image **only** if a real visual resolves — never a stand-in. Slides can only fetch from a URL, so the image must be a direct URL or a Drive file (a `preview_screenshot` or Figma export gets uploaded to Drive first and made link-readable). Read the gray block's `size` + `transform`, `createImage` at those exact bounds, then `deleteObject` the gray block:

```
slides.batchUpdate({ presentationId, requests: [
  { createImage: { url: "<image url>",
      elementProperties: { pageObjectId: "<slide>",
        size: <gray block size>, transform: <gray block transform> } } },
  { deleteObject: { objectId: "<gray block = wu:image:1>" } }
]})
```

If no image resolves, **leave the gray block and prompt the person** — do not fabricate or stand one in.

**Figma frame → image (auto only when the frame is explicit).** A Figma link that points at a selected frame carries the file key and node id: `https://figma.com/design/<fileKey>/File?node-id=1-42` → `fileKey` = the path segment, `nodeId` = `1:42` (the URL's `1-42` with the dash turned into a colon). When you have that node id, render and place the frame:

1. **Export the node to a PNG** with the connected Figma MCP — prefer the **official** Figma export (`download_assets({ fileKey, nodeId, defaultFormat: "png", defaultScale: 2 })`, or `get_screenshot({ fileKey, nodeId })`), which works from `fileKey`+`nodeId` against the cloud and so survives an **unattended** run. (The `figma-console` capture needs the live Desktop Bridge plugin — use it only when it's already connected.) The response is a **short-lived URL**.
2. **Rehost to Drive, don't place the Figma URL directly** — it expires (and Google's fetch may not be able to reach it). Download the PNG, then upload it exactly like any screenshot (the **Drive upload** block below), which gives a stable link-readable URL.
3. **Place it** with the `createImage` block above (gray-block bounds, then delete the gray block). The frame's aspect ratio won't match the block — fit to the block's width and accept letterboxing rather than stretching.

**When the frame is *not* explicit (a bare file link, no `node-id`) — ask, never guess.** Don't auto-pick a frame from the file. On an interactive run, prompt the person to click the frame and paste its link (which will carry the node id), or drop a PNG. On an unattended run, leave the gray placeholder and attach the file link. See [gathering.md](gathering.md#the-image--auto-render-an-explicit-frame-otherwise-ask).

**Prototype link — fixed category label, kept black.** The `wu:proto-link` tag sits on the **text leaf inside a nested button group** (`group → group → [pill, text]`). When a link is added:

1. **Set the label from its fixed category, words only** — in-place replace the placeholder "Prototype link" so the font/size carry over: `Prototype` / `Readout` / `View in Figma` / `View in GitHub` / `View in Slides` / `View in Docs` / `View in Sheets` / `View in {Product}`. **No arrow in the text** — the button art already has one, and adding `→` renders a double arrow. The label is the *category*, never the description, so it stays stable across re-runs. Full label rule (including which category wins) in template-rules.md.
2. **Apply the link + black (`#000000`) + underline + 11 pt** over the whole label explicitly. Do this **every time you touch the slide**, not just on first write: a link pasted by hand in Slides comes out blue, and re-asserting these four is what repairs it. Adding the link resets the run's size and color, so you must re-pin **all four** in the same call — and list every one in the `fields` mask, or the ones you omit revert:

```
{ updateTextStyle: { objectId: "<wu:proto-link text leaf>",
    textRange: { type: "ALL" },
    style: { link: { url: "<url>" },
             foregroundColor: { opaqueColor: { rgbColor: { red: 0, green: 0, blue: 0 } } },
             underline: true,
             fontSize: { magnitude: 11, unit: "PT" } },
    fields: "link,foregroundColor,underline,fontSize" } }
```

If the project has **no** link, hide the button by deleting the **top-level group** (not just the text leaf). By default keep it — the link is one of the most valuable parts of the slide.

**Drive upload** for a screenshot/export:

```
drive.create({ name: "...png", media: <png bytes/path>, mimeType: "image/png" })
drive.permissions.create({ fileId: <imgId>, role: "reader", type: "anyone" })   // link-readable
// url for Slides: https://drive.google.com/uc?export=view&id=<imgId>
```

If "anyone with link" sharing is restricted by the org, share the image with the same people as the deck (viewers may then need to be signed in to see the render). **Note:** a chat-pasted screenshot isn't reachable by the API — it has to land in Drive (or a URL) first, or the person pastes it into the slide manually.

## Failure handling

- If `slides.get` shows the deck was deleted/renamed away, stop and tell the person — don't silently create a second deck.
- If a `createSlide` fails because the `objectId` already exists, you skipped the delete in step 4 — delete then retry.
- Always end by reporting the **deck URL** and exactly what was posted.
