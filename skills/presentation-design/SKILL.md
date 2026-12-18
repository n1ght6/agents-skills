---
name: presentation-design
description: "Create, plan, art-direct, redesign, or review slide decks (PPTX, HTML, PDF, Google Slides); own the narrative, original visual identity, layout routing, and rendered final quality. Use for presentation requests even when no template or reference is supplied. Review and storyboard requests remain read-only or plan-only."
---
# Presentation design — pipeline owner

Follow the user's format, audience, duration, existing brand/template and editability requirements. This skill owns deck-wide design and decisions; the host's presentation/file workflow owns file creation, editing and export. Do not start a second deck engine. An explicit reference or template governs design. Follow the active format workflow for destination and template requirements. For an open brief, develop an original direction after those requirements are settled.

## Route the task
- Storyboard only: use [storyboard](references/storyboard.md); stop at the slide map.
- Review only: use [review and revision](references/review-revision.md), then the visual QA stage if renders are accessible. Do not edit.
- Creation or substantial redesign: follow the pipeline below. Local fixes preserve the current identity and skip concept generation. A visual-direction-only request stops at the concept.

**Boundary example:** If the user asks to correct one overflowing text box in an existing deck, preserve the current design system, make the local fix and inspect the affected render. Do not generate alternative themes. A storyboard-only request ends with the slide map, not a finished file.

For academic defenses only, see [defense checks](references/storyboard.md#defense).

## Production pipeline
1. Brief and story: create a headline chain, slide roles, evidence/gaps and intended takeaway. Choose the output lane using [production lanes](references/production-lanes.md). Use evidence-quality for consequential unsupported claims or an explicit source audit; figure-design owns chart/diagram accuracy and encoding.
2. Art direction: read the sibling `../presentation-art-direction/SKILL.md` (resolve from this skill directory; if not installed use [fallback](references/fallback.md)). For an open brief, shortlist 2–3 truly different visual concepts using its searchable catalog; choose autonomously unless the user requests approval. Define grid, typography, palette, composition rhythm, signature motif, imagery/chart rules and accessibility. Do not ask for example images merely to proceed.
3. Layout planning: read `../slide-layout-library/SKILL.md`. Select semantic compositions per slide and combine/adapt them, rather than copying a deck template. Build a small actual rendered prototype for visually ambitious or new decks (cover + typical + dense; for short decks reduce to one or two). Compare distinct treatments if the decision is material. Lock one design system after visual inspection. Do not force 3 prototypes for routine edits.
4. Production: use native editable text, charts, tables and shapes for editable deliverables; use approved image/vector tools for purposeful assets. Use the actual authoring workflow; use figures, not fake charts. Preserve content, units, notes, citations, accessible text, and data. For HTML keep deck self-contained when feasible, with keyboard/print/reduced-motion support; no external publishing by default.
5. Visual verification: read `../presentation-visual-qa/SKILL.md` and render every final slide when tools permit. Check both contact sheet (rhythm) and full slides (readability, craft, data and geometry). For authorized editing, apply prioritized QA findings through the selected authoring workflow; use at most two targeted fix-and-render passes by default. Never claim rendered approval without actual images. Follow stronger host requirements where applicable.

## Scope and cost
- `artifact-themes` is a token provider, not a second director; use only for requested reusable colors/type or a selected theme. `figure-design` owns figures. `taste-skill`, `impeccable`, `frontend-quality` and `ux-ui-roast` own actual web/product UI, not slides, including HTML decks (except genuine embedded UI work).
- Keep the main model responsible for art direction and aesthetic judgment. Cheap workers may gather sources, implement isolated components or render; no mandatory parallel agents, duplicated reviews or extra benchmark. Do not load every style/layout; search indexes then read only relevant records. No forced card ban: use cards only if semantic grouping needs them; avoid repeated dashboard grids, decorative icons, gratuitous gradients and undifferentiated title/content blocks by default.
- Respect user scope and existing permission gates; no new dependencies, remote uploads, arbitrary scripts, or paid imagery solely because a catalog suggests them. See [integration boundaries](references/integration.md).

Deliver requested artifact or findings; include source/format fidelity, visual inspection coverage and unresolved limitations. Do not claim independence for self-review. Existing [quality provenance](references/quality-provenance.md) and [external research](references/external-sources.md) are reference-only.

## Before work and at completion
Before substantive work, retrieve up to three matching verified records from an existing relevant, authorized lesson journal. Check scope and versions; skip unrelated journals.

At completion, check the requested result. Report PASS / FINDINGS / ERROR / INCONCLUSIVE / NOT RUN, coverage and limits; a successful command does not prove the whole result. Apply the checkpoint in sibling `../engineering-lessons/SKILL.md` yourself. Save only useful evidence-backed observations or compact task outcomes in an existing authorized project journal. Never invent task history, pass off examples as observations, create a journal for trivial work or automatically change global rules.

For relevant nontrivial work only, see [targeted method](references/v5-component-selection.md).

