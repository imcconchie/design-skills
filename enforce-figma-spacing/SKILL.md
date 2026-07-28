---
name: enforce-figma-spacing
description: Preserve and accurately reproduce the spacing and layout of a Figma design when translating it into code (or editing code built from one) — padding, gaps, section spacing, Auto Layout, alignment, and sizing behavior — without normalizing, simplifying, or snapping custom values to the nearest token. Trigger whenever building, modifying, or translating a layout from Figma and spacing fidelity matters: "build this Figma frame", "match the spacing in this design", "the padding doesn't match the mock", "why does my build look off from Figma". Not for deciding what the spacing *should* be (that's a design judgment call, not fidelity) and not for generating new layouts when there is no Figma source of truth to reproduce.
---

# Figma Spacing Fidelity

Follow the spacing and layout decisions in the Figma design as closely as possible.

The Figma design is the source of truth.

## Core rule

Do not reinterpret, normalize, simplify, or "improve" the spacing unless the user explicitly asks you to.

Reproduce the design exactly, including intentional custom or arbitrary spacing values.

## When reading a Figma design

Inspect and preserve:

- Auto Layout direction
- Horizontal and vertical padding
- Gaps between items
- Spacing between sections
- Nested frame spacing
- Alignment
- Distribution
- Width and height behavior
- Fixed, fill, and hug sizing
- Min and max dimensions
- Absolute positioning
- Component and variant structure

## Spacing values

Use the exact values present in the design.

Spacing tokens may be used when they are already applied or when they resolve to the exact value shown in Figma.

Do not replace a custom spacing value with a nearby token merely for consistency.

For example:

- If the design uses 16px, preserve 16px.
- If the design uses a spacing token that resolves to 16px, preserve that token.
- If the design intentionally uses 18px, preserve 18px.
- Do not change 18px to 16px or 20px unless the user asks you to.

## Creating code from Figma

When translating the design into code:

1. Match the Figma spacing exactly.
2. Preserve the visual relationships between elements.
3. Use existing design-system variables or tokens when they match the design exactly.
4. Use custom values when the design uses custom values.
5. Do not introduce framework defaults that alter the layout.
6. Do not collapse different spacing values into one shared value unless the design uses the same value.
7. Preserve desktop, tablet, and mobile differences shown in the design.

## Editing an existing design

When modifying an existing design:

- Change only what the user requested.
- Preserve all unaffected spacing.
- Do not clean up nearby values automatically.
- Do not convert custom values into tokens unless the user asks.
- Do not restructure Auto Layout unless required for the requested change.
- Do not alter component dimensions, alignment, or responsiveness unnecessarily.

## Handling ambiguity

If a value cannot be determined from the design:

1. Inspect the parent frame, nested frames, components, and variables.
2. Use surrounding layout relationships to determine the likely value.
3. Clearly identify any value that had to be inferred.
4. Do not silently invent a value when the design can be inspected further.

## Validation

Before completing the work, compare the result against the original Figma design.

Check:

- Padding on all sides
- Gaps between elements
- Section spacing
- Alignment
- Sizing behavior
- Component dimensions
- Responsive behavior
- Visual rhythm
- Nested Auto Layout settings

Correct any differences that were not explicitly requested.

## Completion summary

After making changes, briefly report:

- What was changed
- Whether exact Figma values were preserved
- Any values that had to be inferred
- Any areas that could not be verified

The goal is fidelity to the design, not automatic standardization.
