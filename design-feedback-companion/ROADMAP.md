# design-companion — roadmap

Planned changes that aren't yet implementable or aren't worth shipping yet. Move from here into `SKILL.md` once the blocker clears or the case is strong enough.

## Scope question — 5-option list with explicit "All of the above"

**Today.** Step 1's scope question uses 4 options (Visual / Usability & flow / States & edge cases / Consistency & coherence) with multi-select, and the question text leads "Select all — pick multiple. For a full design pass, choose all four."

**Desired.** A 5th option, "All of the above," as an explicit shortcut to select all four, plus the auto-appended "Other." Restructured list:

1. Visual
2. Usability & flow
3. States & edge cases
4. Consistency & coherence
5. All of the above
6. Other *(auto-appended by the question UI)*

**Blocked by.** The `AskUserQuestion` tool currently caps at 4 options. When that limit lifts — or when a different question UI is available that supports 5+ — restructure the scope question.

**Why it matters.** Even with the plural-leading copy and multi-select affordance, users sometimes don't realize they can pick multiple. An explicit "All of the above" makes the recommended default a single tap and removes the "did I select enough?" friction.
