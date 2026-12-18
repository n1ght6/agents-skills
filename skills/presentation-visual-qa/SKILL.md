---
name: presentation-visual-qa
description: "Inspect rendered presentation slides for visual craft, legibility, design-system consistency and technical defects when called by presentation-design or when explicitly asked for rendered-slide QA. Review-only unless editing is authorized."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.

# Visual quality gate
Read [rubric](references/rubric.md) and use the existing deck renderer. Inspect actual rendered contact sheet for overall sequence, then individual slides at intended size; cover every final slide if feasible or required. Record coverage and limitations. Optional [geometry helper](scripts/check_geometry.py) checks [normalized slot manifests](references/manifest.md) only: bounds and unexpected overlaps, not actual text rendering. Optional [contact sheet](scripts/contact_sheet.py) uses existing Pillow only; no auto-install. Prefer existing host layout validators and renderers over duplicates.

Check evidence fidelity (units, labels, source data, limitations), focal point and hierarchy, alignment, typography/glyphs, contrast, image crop, semantic relation, native editability, reading order, and slide-to-slide rhythm. Report exact slide, issue, audience impact, severity, targeted correction. A render free of overlaps can still be aesthetically weak. Fix the biggest issues when editing is authorized; re-render changed slides and affected neighbors, and verify final deck. At most two targeted passes by default; stop sooner when resolved. If no image render exists, report visual status as unverified, not passed. Do not claim independent QA for self-review or infer native editability/accessibility from screenshots alone.

For relevant nontrivial work only, see [targeted method](references/v5-native-objects.md).

Use bundled Codex Python with Pillow if system Python lacks it. Return prioritized findings to the owner; apply authorized edits through the authoring workflow and recheck affected renders.
