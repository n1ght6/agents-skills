---
name: presentation-art-direction
description: "Specialized creative-direction and visual-identity stage for slide decks; use when called by presentation-design or when explicitly asked for a slide aesthetic, original design system, or art direction. Does not own complete deck production or generic UI design."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.

# Slide art direction
Start from subject, audience and communication objective, not adjectives. User brand/reference has priority. For a new open design, retrieve a few style records from [catalog](assets/styles.json) using [catalog search](scripts/styles.py); do not load the entire catalog in the main context. Optional [visual gallery](assets/style-gallery.html) shows original illustrative treatments, not finished deck templates. Read [creative protocol](references/creative-protocol.md) and [design-system contract](references/design-system.md) when needed.

Shortlist by semantic fit and medium; select 2–3 distinct concepts (different grid, hierarchy, imagery, density, not just colors). State tradeoffs and choose a coherent direction without approval when user delegated it. For ambitious creation compare rendered prototypes in the actual deck workflow; do not generate paid images simply to select colors. Lock design tokens, typography/fallbacks, grid, motif, image/figure treatment, section rhythm and content density. Return concise design brief to presentation-design; no independent editing unless parent requests implementation. Keep accessibility, Cyrillic support and native editability in mind. Actual rendering and final QA belong to presentation-design and presentation-visual-qa.

For relevant nontrivial work only, see [targeted method](references/v5-deep-style.md).

For additional visual references, select a relevant category from the [external design catalog](../presentation-design/references/upstream-design/INDEX.md).
