---
name: slide-layout-library
description: "Select or adapt semantic slide compositions and implement bounded slide layout components when presentation-design calls this stage or the user explicitly requests slide composition. Not a complete deck workflow or fixed template pack."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.

# Semantic slide composition
Use [layout catalog](assets/layouts.json) through [search helper](scripts/layouts.py); query by purpose (data, architecture, process, opening, comparison, research, etc.) and read the selected records only. View the original [wireframe gallery](assets/layout-gallery.html) when selecting geometry. These are adaptable archetypes, not a mandatory template. Each slot is x/y/w/h in percentages of the slide, origin top-left. Convert to the actual slide aspect ratio and margins. Use semantic roles, not arbitrary rotation of layouts. Choose by relationship: compare → matched scale, process → ordered direction, data → evidence-first, argument → focal point.

Follow the design-system contract from presentation-art-direction and the deck brief. Vary density and rhythm, preserving repeated comparison layouts when useful. Use one focal point and a clear reading order. Never distort images, fabricate evidence, or rasterize editable text. Verify the actual text fits, chart labels are legible, and intended overlap is documented. Adapt to native shapes/chart APIs or HTML/CSS per [implementation patterns](references/implementation.md). Final QA belongs to presentation-visual-qa; no extra artifact creation without scope.

For relevant nontrivial work only, see [targeted method](references/v5-content-fit.md).

Optional native components: `examples/components.cjs` implements 12 bounded editable treatments (comparison, metric, editorial, process, ablation, table, paired images, qualitative grid, tradeoff, latency, finding, timeline) for an existing PptxGenJS slide. Source slots are optional in all 47 wireframes; adapt to contrast and actual content. Not all 47 layouts have executable renderers; review actual content fit. Use [component contract](references/components.md).

For additional composition references, consult the [external design catalog](../presentation-design/references/upstream-design/INDEX.md) and adapt selected patterns to the target format.
