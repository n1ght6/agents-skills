---
name: figure-design
description: "Design, create, or critique exportable data charts and explanatory diagrams for reports, papers, and presentations. Use for standalone figures or visuals embedded in a deliverable. In-chat interactive exploration and native spreadsheet charts follow their own workflows."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Figure design

Establish the takeaway, audience, final insertion width or slide size, and required output. A projected slide needs visible labels and a clear focal point at distance. A report or paper can support denser annotation, consistent panel labels, and a caption with sources. Respect the destination template and submission requirements.

## Data charts

- Inspect source data and definitions before choosing an encoding. Use bars or dots for category comparison, lines for ordered trends, scatter for relationships, and distributions when spread matters. Prefer small multiples on comparable scales when series crowd a single plot.
- Check units, denominators, sorting, aggregations, missing values, sample sizes and uncertainty. For bar lengths use a zero baseline unless the encoding is explicitly a deviation or interval. Label log scales, transformations or discontinuities and verify their interpretation. Preserve gaps where observations are missing. Mark measured, estimated and simulated values distinctly where relevant.
- Use hierarchy to emphasize the comparison. Label series directly when space permits. Use color with another cue such as shape, line style or labels, and confirm contrast. Keep categories and units consistent across panels. State what error bars represent. Preserve the data source and significant caveats in or near the figure.

## Explanatory diagrams

- Identify the nodes, relationships and direction before laying out. Choose a process flow, sequence, hierarchy or architecture view according to the question. Use swimlanes where ownership matters and panels where combining levels would obscure the explanation.
- Give each diagram a clear reading direction. Name decision branches and distinguish data flow, control flow, and dependencies if they coexist. Group boundaries by meaning. Trace arrows against the source process or system and mark uncertain or proposed parts.
- Use editable vector or diagram source where appropriate. Mermaid, Graphviz or native slide shapes can serve structured diagrams. Choose the tool according to the required artifact and existing environment.

## Export and verify

Use available plotting tools and keep source data and generation inputs traceable. Prefer SVG or vector PDF when supported by the destination, and a PNG at the resolution needed for the actual insertion size otherwise. Check the exported or embedded result at that size. Inspect labels, cropping, font fallback (including Cyrillic where used), legends, color-independent distinctions, and line weight. Cross-check representative values or paths against their source. For review only, locate each issue and propose a concrete fix. Use the destination workflow for document, presentation, or spreadsheet edits.

Reference approaches for specialized work include [K-Dense scientific visualization](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-visualization), [K-Dense scientific schematics](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-schematics), and [AntV chart selection](https://gpt-vis.antv.vision/docs/agent-skill).

For embedded deck visuals, follow the locked design system from `presentation-design` and the selected semantic geometry from `slide-layout-library`; keep this skill responsible for accurate encodings, diagrams and figure export only. Whole-slide composition and final deck QA belong to the presentation pipeline.

For relevant nontrivial work only, see [targeted method](references/v5-cv-and-research.md).
