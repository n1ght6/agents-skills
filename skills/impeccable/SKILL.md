---
name: impeccable
description: "Apply targeted visual or UX refinement to an existing interface: polish, clearer copy, hierarchy, layout, motion, onboarding or removal of generic template patterns. Preserve deliberate brand choices. Use frontend-quality for functional/responsive/accessibility defects, ux-ui-roast for a requested roast, and taste-skill for new marketing art direction. Excludes slide decks, including HTML presentations; use presentation-design."
---

> Local Codex edition, 2026-12-18. Adaptation or companion guidance for [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/c3bb418ee38ee49a6b999b7752c1368f3123a2bd). Local changes include routing, scope and verification guidance. Apache-2.0 terms for upstream material.

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Purposeful interface refinement

Read the existing UI, tokens and any PRODUCT.md and DESIGN.md. Decide what success means on this surface: persuade, operate, read or experience. Keep changes within the requested move and preserve identity and behavior unless the brief changes them.

For a review/check/diagnosis request, give evidence-backed suggestions without changing source. For a refinement request or bare invocation with an existing interface, diagnose, implement the smallest useful changes and inspect the result. If only screenshots are available, give a concrete redesign proposal; do not claim source edits.

Polish hierarchy and alignment; distill repeated content or competing actions; improve type and spacing as a system; adapt to realistic content; use motion to communicate feedback; clarify labels; expose a clear first action and recovery path. Extract only repeated patterns evidenced in code.

For generic template/AI-slop concerns, read [contextual refinement](references/contextual-refinement.md). A gradient, radius, repeated card or serif is not a defect by itself. Explain the audience/task harm before removing a pattern; preserve approved brand exceptions.

Capture the relevant baseline and compare final rendered states at matching sizes. Preserve semantic controls, keyboard/focus, responsiveness, reduced motion, factual promises and legal text. Use frontend-quality's existing checks when functional regression verification is needed; do not duplicate its full audit or start an unrelated redesign. Use a recoverable source diff, inspect shared-component effects and run relevant existing checks. Stop after at most two fix/check passes by default, or earlier when improvements are verified or further changes offer no benefit.

Return the changed interface or precise proposal, concise reasons for material edits, actual before/after verification and unresolved limitations. Never report rendering or accessibility verification that did not occur. Follow the selected Sites or host workflow; install no upstream hooks or extra toolchain.

Adapted for Codex from [pbakaus/impeccable](https://github.com/pbakaus/impeccable), revision c3bb418ee38ee49a6b999b7752c1368f3123a2bd. Added methods: [quality integration](references/quality-provenance.md).

Slide decks (including HTML) route to `presentation-design`; use this skill only for a genuine website/UI or embedded UI task, not as a second presentation pipeline.

For relevant nontrivial work only, see [targeted method](references/v5-contrastive-review.md).
