# Template selection & week assembly

The deck holds a **library of template slides** the designer maintains; the skill picks the right one and fills it. This file is the ruleset.

## Principle: show, don't tell

Always lead with images. Pick an image template whenever the week has any usable visual; **text-only is the last resort.** When it's unclear whether a week has a visual, try to *source* one (see Image sources) before falling back to text.

## Select by KIND, never by slide number

Slide positions shift as the deck grows, so never select by position. Each template carries a **kind + capacity** tag in its speaker notes, e.g. `wu:template kind=images-no-proto cards=2`. The skill reads the library once, builds a catalog, and selects from that.

| kind | when to use | today's slides* |
|---|---|---|
| `images-no-proto` | several images, no prototype | 8–9 |
| `images-with-proto` | images linked to / embedding a prototype | 10–12 |
| `hero` | one big moment of the week | 13–14 |
| `text` | text-only fallback | 15–17 |
| `divider` | "Stylized Divider" that opens each week | 6 |
| `closer` | slide that ends each week | 20 |

*Numbers are only a snapshot — the tags are the source of truth.

## Selection logic (per person, per week)

1. Collect the week's highlights and their visuals; note which visuals link to or embed a prototype.
2. Choose:
   - exactly one standout highlight → `hero`
   - multiple highlights, any tied to a prototype → `images-with-proto` (capacity matching the # of highlights)
   - multiple highlights, none with a prototype → `images-no-proto` (capacity matching the # of highlights)
   - no usable visual at all → `text`
3. Prefer the image kinds. Reach for `text` only when no visual can be sourced.

## Week assembly — reverse chronological

Each week is a block: **`divider` → each person's content slide(s) → `closer`.**

Weeks run **newest-first**. A new week's block inserts right after the cover (slide 1), pushing older weeks down. The `divider` replaces the old plain "Week of …" title slide.

## Header on every content slide

Two tags, identical across all content templates:
- `wu:team` → the person's team/squad (from the *Newsgroup Design Onboarding* doc; Jasmine & Iain → Newsgroup Design).
- `wu:name` → the person's **First Last**.

(Replaces the old "Section / Subsection" wording.)

## Filling a chosen template

1. Duplicate the template (`duplicateObject`).
2. On the duplicate, find slots by their alt-text tags (tags survive duplication): `wu:image:N`, `wu:caption:N`, `wu:proto-link:N`, `wu:team`, `wu:name`.
3. **Images:** `replaceImage` (CENTER_CROP) into each `wu:image:N`.
4. **Captions:** title line = Inter Tight **Bold** 10pt, description = Inter Tight regular 10pt.
5. **Prototype link:** set as a hyperlink on the template's `wu:proto-link:N` slot.
6. Move the filled slide into the correct week block.

## Slot tags by template kind

Image-card templates (`images-no-proto`, `images-with-proto`): `wu:image:1..N`, `wu:caption:1..N` (caption = bold Inter Tight title line + regular description), `wu:team`, `wu:name`. Decorative icons, rounded-rect backers, and number badges are left untagged.

**Text templates** (`text`): `wu:team` (where "Section" is), `wu:name` (where "Subsection" is), and `wu:summary` for the one-line summary of what's happening. If the template has sub-sections (like the category / numbered variants), tag each as `wu:header:1..N` + `wu:body:1..N`. Keep it to a tight summary — text is the fallback, so it should still read fast.

**`hero`** (one big moment): `wu:image:1` (the big screenshot), `wu:eyebrow`, `wu:point:1..3` (short feature points), `wu:team`, `wu:name`. Mobile variant also has `wu:summary` + one stat (`wu:stat-label` / `wu:stat-value`); desktop variant has two stats (`wu:stat-label:1`/`wu:stat-value:1`, `wu:stat-label:2`/`wu:stat-value:2`). Fill only the slots you have content for; leave the rest as-is or clear them.

**4-topic overview** (`images-no-proto`, but really 1 image + 4 topics): `wu:image:1` (one big image), `wu:header:1..4` (topic titles), `wu:body:1..4` (topic descriptions), `wu:team`, `wu:name`.

Tags go in each element's **alt-text Description** field (right-click → Alt text). They're invisible on the slide and survive duplication, which is how the skill finds slots on a filled copy.

## Preserve type styling when filling text (important)

Clearing a text box completely (`deleteText` ALL) and then typing **drops the box's formatting** — the new text falls back to a default size/weight/font.

**Use the in-place method (preferred):** insert the new text at index 0, then delete the *old* trailing text. The inserted text inherits the style of the adjacent character, so size, weight, font, and color all carry over. This is the reliable way.

**Why not just read-then-reapply the run style:** some formatting (notably **bold** on titles/headers) is *inherited* from the placeholder/paragraph, not stored on the text run — so reading the run style misses it and the re-applied text comes out un-bold. If you must clear-and-retype, you have to set those inherited attributes explicitly. The in-place method avoids the whole problem.

For reference, the text "categories" template renders: **eyebrow/title 18pt bold**, summary 10pt regular, **category headers 12pt bold**, body 8pt regular, team/name 6pt regular — all Inter Tight.

## Images: masking & rounded corners

The Slides API **cannot apply a shape mask** to an image — it's an editor-only action. So each template's image placeholder is **masked to the rounded rectangle once, by the designer** (select the placeholder image → Mask image → rounded rectangle, sized to the frame). After that, `replaceImage` **preserves the mask and rounded corners** while cropping the new image to fill (CENTER_CROP). One-time, designer-owned setup per template.

## Image sources (auto-grab what's possible, prompt for the rest)

In priority order:
1. **Figma frame** — export PNG → upload to Drive → `replaceImage`. Best for design work.
2. **Running prototype** — `preview_screenshot`.
3. **A web page / doc** — open in Chrome and screenshot (e.g. a doc title). Requires the Claude-in-Chrome extension connected.
4. **No clean capture hook** (e.g. "the skill mid-run") — at the review step, prompt the person to drop the image into the slot.

Every visual is confirmed at the review step before posting.
