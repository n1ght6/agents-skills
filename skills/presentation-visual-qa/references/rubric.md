# Visual QA rubric — qualitative, not a synthetic score

| Lens | Good | Failure and fix |
|---|---|---|
| Story and focal point | Audience immediately sees what matters | Competing headlines/graphics: select a primary claim and proof |
| Composition | Clear alignment, deliberate scale, usable negative space | Generic repeated boxes, arbitrary gaps: adapt semantic archetype and grid |
| Typography | Consistent roles, readable line length and contrast | Tiny body, font fallback or broken Cyrillic: edit copy, test glyphs, change size/family |
| Evidence | Accurate values, units, source, limitations and encoding | Misleading axis, invented chart, buried qualification: fix evidence before styling |
| Visual craft | Subject-specific motif; restrained, cohesive art direction | Decorative shapes unrelated to content: remove or replace with evidence |
| Imagery | Relevant, intentional crop and rights | Generic stock, bad crop, hallucinated UI: use real/authorized visual or label illustration |
| Rhythm | Deliberate alternation of density; recurring system | Monotonous sequence or random style switches: adjust sequence while preserving comparability |
| Technical | No unintended overlap, clipping, off-slide, bad wrapping | Verify renderer, adjust geometry or content; document intentional layers |
| Delivery | Required editable objects, notes and format retained | Flattened slides or missing notes: fix via native authoring, disclose unavoidable limits |

Severity: blocker (material falsehood, missing essential content, unreadable key evidence, wrong format); major (substantial comprehension or visual-quality harm); minor (local friction); polish (optional preference). No quota. For each issue: slide/element, observed issue, impact, severity, fix. Keep a log of rendered slide IDs, inspection coverage, remaining limitations and final render after fixes. Check actual slides at distance or full resolution as appropriate. For review-only do not edit. For original deck generation, inspect one representative dense and sparse prototype before committing to many slides if cost warranted.
