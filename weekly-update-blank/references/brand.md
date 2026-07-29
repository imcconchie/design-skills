# Central Design / Yahoo brand for the deck

The deck must look like it came from Central Design, because a lead takes it to leadership. That's inherited for free: the deck is created by copying the **org starter deck** (`config.starter_deck_id`), which was itself built from the official brand template (`config.brand_template_id`) — so the brand theme carries through without re-styling anything by hand.

This file is the fallback reference: the specifics to match if you ever style a slide manually (e.g. a custom text box) so it stays on-brand.

## Source

- **2026 Yahoo Slides Template (InterTight)** — the authoritative styling source. `config.brand_template_id` points at it; the starter deck (`config.starter_deck_id`) is a derivative of it that adds the skill's slide-template library.
- Format precedents for a *weekly design update* specifically: "[Y! News + YC] This week in design" and "Design Fridays Update" — look at these for how a weekly slide is laid out, not for theme.

## Typeface

- **InterTight** throughout. Copying the template carries this automatically. If you set a font explicitly, use `Inter Tight`.

## Palette (use these only — the template locks to this top row)

| Name | Hex | Use |
|---|---|---|
| Yahoo Purple | `#7D2EFF` | Primary accent — sparingly (headings, key callouts) |
| Dark Purple | `#461F8C` | Deeper accent |
| Lavender | `#A981E8` | Soft accent |
| Light Purple | `#D0B5FF` | Backgrounds / fills |
| Green | `#008F59` | Positive / "shipped" status |
| Dark Green | `#104210` | — |
| Light Green | `#E0F1A1` | — |
| Yellow | `#F8FB4C` | Highlight, very sparing |
| Charcoal | `#1D1D1E` | Primary text |
| Black | `#000000` | Text / outlines |
| Mid Gray | `#787878` | Secondary text |
| Gray | `#D5D5D5` | Dividers |
| Light Gray | `#EBEBEC` | Subtle fills |
| Dolphin | `#4AC1E9` | Accent blue (charts) |

Avoid any color outside this set (grays excepted for charts/diagrams).

## Layouts (confirmed from the template, 2026-06-02)

Match by **`displayName`** at runtime — layout `objectId`s change when the template is copied, but display names carry over. The real layouts in the template:

| displayName | Use it for |
|---|---|
| `Content, Title and Text Content (2 Columns)` | **Person's weekly slide** — title (Name — Week), bullets in one column, the visual in the other. The default choice. |
| `Content, Title and Text Content` | Person slide with no visual (text only). |
| `Primary Title Slide  - small, purple` | **Weekly divider** ("Week of …"). |
| `Intro title` / `Primary Title Slide` | Deck cover. |
| `Content, Title Only` | A clean slide where you place your own boxes. |
| `Blank [Light]` / `True Blank White (2025)` | Fallback if you must hand-place everything. |

**Avoid** any layout whose name contains "DO NOT USE" (`Palette Utility Slide - DO NOT USE`, `TEMPLATE INFO SLIDE - DO NOT USE`) and the `TEMPLATE Asset Slide`.

The template's own examples are exec updates in a *Name · Topic · Date* pattern (e.g. "Kat Downs Mulder — Home & News Update"), which is exactly the shape of a per-person weekly slide.

## Slide dimensions

The deck is 16:9 at **9144000 × 5143500 EMU = 720 × 405 pt** (10" × 5.625"). When you place your own text boxes/images, keep coordinates inside 720 × 405 pt. (914400 EMU = 1 inch; 72 pt = 1 inch.)

## Image styling

When placing a screenshot, match the template's image treatment: 1px black outline, subtle drop shadow, rounded corners. Keep visuals to 1–2 per slide so the layout stays clean. Prefer the right-hand column of the 2-column layout.
