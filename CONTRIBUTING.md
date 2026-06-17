# Contributing to design-responsibilities-skills

This repo collects Claude Code skills that help anyone take on **product design responsibilities** — across roles, teams, and surfaces. The bar for inclusion is intentionally specific: a skill belongs here if it serves the responsibility broadly, not if it only serves one team, product, or codebase.

If you're proposing a skill, the four-question checklist below is the same one a maintainer will run during review. Walk through it before opening a PR — it'll save a round trip.

## The four-question checklist

### 1. Responsibility test — does this apply across roles and teams?

> *Could anyone performing a product design responsibility — designer, engineer, PM, researcher, content designer — reach for this regardless of which team or product they're on?*

**Likely fits:**
- "Critique this UI from a design perspective" — any role, any product
- "Calibrate a design project before diving into pixels" — any team, any surface
- "Translate research findings into a design brief" — any researcher, any project

**Likely doesn't fit:**
- A skill that names a specific repo, codebase, design system, surface, or team in its trigger
- A skill tuned to one product's quality bar or one team's workflow
- A skill that references proprietary internal tools by name

If your skill's trigger only fires inside one repo or for one team, it probably belongs in your personal `~/.claude/skills/` or a team repo — not here.

### 2. Trigger test — is it obvious when to use this, and when not?

> *Reading the skill's description, can someone tell exactly when to invoke it — and when a different skill (or no skill) is the right call?*

A good trigger is specific, observable, and falsifiable. *"When the user is working on design"* is too broad. *"When the user shares a screenshot, PR, spec, or ticket and wants a designer's read on UI built without one"* is specific enough that a reader knows when it applies and when it doesn't.

Your `description` frontmatter should make both clear:
- **When to use it** — concrete situations, ideally with example phrases that should trigger it
- **What it doesn't cover** — closely-related situations where this is the wrong tool

### 3. Generality test — does it work across product shapes, or scope itself honestly?

> *Will this produce useful output across the full range of contexts its trigger covers?*

Some skills genuinely apply to any product context (a project calibrator, a critique tool). Others are narrower but still org-relevant (a skill for editorial workflows, say, or mobile launch readiness). Either is fine — but if the skill is narrower, declare the scope **in the description**, not in a footnote. Users shouldn't discover the boundary by getting nonsense output.

### 4. Quality evidence — have you shown it works?

> *Have you validated that the skill actually does what its description claims, across the situations it's meant to cover?*

For judgment-heavy skills (critique, calibration, synthesis), include an `evals/` folder with example prompts and the expected shape of output. See [`design-project-calibrator/evals/evals.json`](design-project-calibrator/evals/evals.json) for the format — each entry has `id`, `name`, `prompt`, `expected_output`, and `files`.

For more mechanical skills, a few worked input → output examples in the PR description are enough. The point is: a reviewer should be able to see that this skill behaves the way you claim, not just take your word.

---

## Skill structure

Each skill lives in its own folder at the repo root:

```
<skill-name>/
├── SKILL.md          (required)
├── agents/           (optional — subagent definitions the skill dispatches)
│   └── <agent>.md
└── evals/            (recommended for judgment-heavy skills)
    └── evals.json
```

### SKILL.md conventions

Start with YAML frontmatter:

```yaml
---
name: skill-name
description: A specific, trigger-rich description. State when to use it (with example phrases that should fire it), what it produces, and what makes it especially useful. This is what Claude uses to decide when to load the skill, so vagueness here means it won't fire when it should — or will fire when it shouldn't.
---
```

The body of `SKILL.md` is the actual instructions Claude follows when the skill loads. Treat it like a prompt: scoped, testable, and clear about what *not* to do as well as what to do. Look at the existing skills in this repo for shape and tone.

### evals.json format

```json
{
  "skill_name": "<skill-name>",
  "evals": [
    {
      "id": 0,
      "name": "short-case-label",
      "prompt": "What a user would actually send",
      "expected_output": "Description of what a good response looks like — what it covers, what it avoids, what shape it takes",
      "files": []
    }
  ]
}
```

Aim for evals that cover the typical case, an edge case, and at least one case where the skill should *decline* or scope itself — those are the ones that catch overreach.

---

## Submitting

1. **Branch off `main`**: `git checkout -b add-<skill-name>` (or `update-<skill-name>` for changes)
2. **Add your skill folder** with `SKILL.md` (and `evals/` if applicable)
3. **List it in the README** — add a row to the Skills table and a line to the install block. A PR check (`README skills check`) will fail if a skill folder isn't listed, so do this before opening the PR. To check locally: `python3 .github/scripts/check_readme_skills.py`
4. **Open a PR.** In the description:
   - The product design responsibility this skill covers
   - The trigger and non-trigger conditions
   - How you've validated it — link to evals, or paste a couple of worked examples
   - Anything you considered and rejected (helps reviewers understand the design)
5. **A maintainer reviews against the checklist above.** Most rejections come from skills failing the **responsibility test** — the skill is good but team- or repo-specific. We can usually suggest where it should live instead.

## Updating an existing skill

Same flow: branch, edit, PR. If your change materially shifts when the skill fires or what it returns, update the description and the evals to match. For small fixes (typo, tightening a phrase), say so in the PR.

## Skill review cadence

Maintainers re-review every skill in this repo **monthly** — catching broken triggers, stale references, or skills that no longer reflect current practice. If you find something off between reviews, open an issue or a PR.

## Questions

Open an issue, ping the maintainer, or drop into `#design-ask` on Slack (or DM Jasmine Christensen).
