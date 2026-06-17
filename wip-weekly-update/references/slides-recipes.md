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

**Pull it all in one read — use a `fields` mask, don't round-trip.** A bare `slides.get` returns the whole presentation (every style on every run) and you'll end up calling it repeatedly to chase down notes-shape IDs and the nested proto-link group. Instead, request exactly what the post needs in a single call:

```
fields=slides(objectId,
  slideProperties(notesPage(pageElements(objectId,shape(text(textElements(textRun(content))))))),
  pageElements(objectId,description,
    shape(text(textElements(textRun(content)))),
    elementGroup(children(objectId,description,
      elementGroup(children(objectId,description,shape(text(textElements(textRun(content))))))))))
```

That one mask gives you, per slide: its `objectId`, the **speaker-notes shape `objectId` + text** (for finding templates by `wu:template kind=…` tag and for stamping), every element's **alt-text tag** (`description` = `wu:project`, `wu:body`, `wu:proto-link`, …) and text, **and** the nested button-group structure so you can locate the `wu:proto-link` text leaf — all without a second read. (Tip: count your parens — the API rejects an unbalanced field mask.) Re-read only after you've duplicated slides, to grab the *new* copies' freshly-assigned notes-shape IDs for stamping.

### Pick layouts by name

Layout `objectId`s change when the template is copied, so match by **`displayName`** at runtime. The template's confirmed layouts (full list in [brand.md](brand.md)):
- **Cover / one-off title slides** → `Primary Title Slide  - small, purple`.
- **Content slides are not built from a layout** — they're filled copies of the `wu:template kind=project` template (see §4), and the divider/closer are filled copies of their templates (see §3).
- **Avoid** anything named "DO NOT USE" and `TEMPLATE Asset Slide`.

Capture the chosen layout `objectId`s from `slides.get` before creating slides. If you can't confidently match a layout by name, fall back to a `Blank [Light]` layout and style text boxes per brand.md — but prefer the named layouts.

## 3. Week block (divider + squad dividers + closer)

Each week is a block, **grouped by squad**: `divider → (squad-divider → that squad's project slides) per squad → closer`. The divider, squad-divider, and closer are existing **templates** in the library (tagged `wu:template kind=divider` / `kind=squad-divider` / `kind=closer`) — duplicate them, don't build from a layout.

For a new week:
1. Duplicate the **`divider`** template (id `divider_<week_key>`); in-place fill `wu:week` with the **Friday date** (`MMM D, YYYY`, no "Week of") and `wu:team`. Fill **every** element tagged `wu:week` — the week divider carries the date in more than one spot.
2. For each squad with updates, duplicate the **`squad-divider`** template (id `squaddiv_<week_key>_<squad-slug>`); fill `wu:squad`, `wu:week`, `wu:team`, and `wu:members` — the latter **from `config.json`**: every member whose `squad` matches, as `First Last`, joined with `&` (or commas + `&` for 3+).
3. Duplicate the **`closer`** to sit after the last squad's slides.

Weeks run **newest-first**: insert the block right after the cover. Use `updateSlidesPosition` to order `divider → [squad-divider → its project slides] … → closer` (move one slide at a time, or list in current presentation order — see §4).

## 4. Fill a project slide (duplicate the template)

There's **one content template**, tagged `wu:template kind=project`. Find it by reading the library slides' speaker notes; duplicate it **once per project**.

Per-project deterministic id: `wk_<week_key>_<firstname>_<project-slug>` → e.g. `wk_2026_06_01_jasmine_weekly-update-skill`. **If it already exists** (re-run): delete first, then recreate — subject to the hand-edit check in 4b.

**Duplicate, remapping the slots you'll fill** (object ids must be ≥ 5 chars; alt-text tags also survive duplication, so you can find slots by tag instead of remapping):

```
slides.batchUpdate({ presentationId, requests: [
  { duplicateObject: { objectId: "<template kind=project>", objectIds: {
      "<template>":      "wk_2026_06_01_jasmine_proj1",
      "<wu:squad el>":   "p1_squad",
      "<wu:week el>":    "p1_week",
      "<wu:project el>": "p1_project",
      "<wu:body el>":    "p1_body",
      "<wu:name el>":    "p1_name" } } }
]})
```

`duplicateObject` inserts each copy **right after the source**, so several copies land in reverse order. For `updateSlidesPosition`, either list slides in their **current** presentation order, or move them **one at a time** into the week block.

**Fill text in place** so the template's styling (size/weight/font/color) is inherited — never `deleteText` ALL then retype (that drops inherited bold). For each text slot, insert at index 0, then delete the old trailing text:

```
{ insertText: { objectId: "p1_squad", insertionIndex: 0, text: "Newsgroup Design" } },
{ deleteText:  { objectId: "p1_squad", textRange: { type: "FROM_START_INDEX", startIndex: 16 } } }
```

(`startIndex` = length of the new text; this drops the old text + its trailing newline, leaving yours.) Do the same for `wu:week` (Friday date, `MMM D, YYYY`), `wu:project`, `wu:body`, `wu:name`. Leave the auto page-number placeholder alone. Then handle the image + prototype link (§5) and stamp the notes (§4b).

## 4b. Don't clobber hand-edits (stamp + compare)

People edit their own slide directly in the WIP deck, so a re-run must not silently overwrite their changes. Use the slide's **speaker notes** as a tamper-check:

- **When the skill writes a slide,** also write a stamp into its speaker notes (the notes page's shape), e.g. `weekly-update:stamp:v1:<short hash of the body text the skill inserted>`. Speaker notes don't show on the slide, so this is invisible in the read-out.
- **Lock flag.** When someone finalizes a slide early (PTO case), append `weekly-update:locked` to the same notes. A scheduled/unattended run that sees `locked` skips that person entirely. Locking is removed by re-running interactively and choosing to unlock.
- **On a re-run,** read the existing slide's body text and its stamp. Recompute the hash of the *current* body and compare to the stamped hash:
  - **Match** → the skill's own content is untouched; safe to delete + recreate with the refreshed draft (re-stamp it).
  - **Mismatch / no stamp** → someone hand-edited it (or it predates stamping). Do **not** overwrite on an unattended run. On an interactive run, show the diff and ask before replacing.

To read/write notes: `slides.get` with `fields=slides(objectId,slideProperties(notesPage(pageElements(shape(text)))))` gives the notes; write with `insertText`/`deleteText` targeting the notes shape's `objectId`.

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

**Prototype link — host-based label, kept black.** The `wu:proto-link` tag sits on the **text leaf inside a nested button group** (`group → group → [pill, text]`). When a link is added:

1. **Set the label from the host** — in-place replace the placeholder "Prototype link" so the font/size carry over: `View in GitHub` / `View in Figma` / `View in Docs` / `View in Slides` / `View in {Product}`, or `View Prototype` for an interactive prototype (a deploy/product URL, or a repo that runs as a clickable prototype). Full label rule in template-rules.md.
2. **Apply the link + black (`#000000`) + underline** over the label, explicitly, so it does *not* flip to link-blue:

```
{ updateTextStyle: { objectId: "<wu:proto-link text leaf>",
    textRange: { type: "ALL" },
    style: { link: { url: "<url>" },
             foregroundColor: { opaqueColor: { rgbColor: { red: 0, green: 0, blue: 0 } } },
             underline: true },
    fields: "link,foregroundColor,underline" } }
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
