# Geometry and implementation
Coordinates represent proportions, not hard layout obligations. For 13.333 × 7.5 inch PPTX, convert x and w by 13.333/100, y and h by 7.5/100. For 1920 × 1080 HTML, convert using percentages or a scaled fixed stage. Use the actual slide dimensions from the host, not assumed 16:9 when the user requested another ratio. Keep live text in native boxes; allow wrapping and fit through editing, composition changes or splitting, not unchecked shrink-to-fit.

- PPTX: PptxGenJS or existing native editor; use actual editable charts/tables for source data where supported. SVG for custom illustrations only, with native labels when appropriate. Verify installed renderer and fonts. Keep authoring source when requested. See https://gitbrent.github.io/PptxGenJS/ for API patterns.
- HTML: CSS Grid or absolute slots inside a fixed aspect-ratio stage; explicit overflow, stable line height, responsive stage scaling, local assets, keyboard navigation, print page breaks and reduced motion. Do not assume HTML→PPTX preserves editability.
- PDF: export target deck via approved renderer; verify page size and clipping. No silent substitution for editable output.
- Native Google Slides: use available native editing workflow, preserve master when supplied. Unsupported features require a fallback or disclosure.

A slot is a semantic region, not a rectangle to fill with a card. Use no background or border unless necessary. Intentional layers (full bleed imagery, labels, inset annotation) need separate semantic marking; test contrast, z-order, and safe area. A visual can be a chart, diagram, real image, or generated illustration with provenance. Don't use image generation for accurate data graphs.

See the original [HTML geometry example](../examples/layout-demo.html) and [PptxGenJS geometry example](../examples/layout-demo.cjs). They are small editable authoring examples; use actual content and existing format tools, no automatic dependency install.
