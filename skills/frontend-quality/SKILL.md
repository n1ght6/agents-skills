---
name: frontend-quality
description: "Inspect and improve functional, responsive and accessibility quality of an existing web UI, or design a new non-marketing product UI. Review-only requests leave source unchanged. Use impeccable for targeted visual/UX polish, ux-ui-roast for an explicit roast, and taste-skill for new marketing art direction. Excludes slide decks, including HTML presentations; use presentation-design."
---

> Local Codex edition, 2026-12-18. Adaptation or companion guidance for [anthropics/skills](https://github.com/anthropics/skills/tree/ca45fc496a3436251f191354091d557da31c15b5). Local changes include routing, scope and verification guidance. Apache-2.0 terms for upstream material.

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Interface design and browser QA

Respect the current product, design system, audience and platform. If Sites is selected, keep its build, preview, publication and browser rules. Do not create a parallel site or browser toolchain.

## Choose the task

- For a review, audit or request to check: report findings without editing. For improvement, repair, or a bare invocation with an existing UI: diagnose, fix confirmed in-scope defects, and verify them again. Do not turn a defect repair into a redesign.
- For a new non-marketing product UI: establish clear hierarchy, spacing, color roles, responsive behavior and the primary action using actual content. Include loading, empty, error and disabled states. Preserve the established brand.
- Targeted aesthetic and UX refinement belongs to impeccable. React rendering/component internals belong to react-engineering. An explicit UX roast belongs to ux-ui-roast.

## Inspect and improve

Read relevant source and inspect actual rendered states. For responsive/interaction work, read [browser QA](references/browser-qa.md). Check semantics, accessible names, keyboard operation, visible focus and restoration, contrast, reduced motion, zoom, reflow, touch targets and understandable feedback as relevant to scope.

Group findings by component/root cause. Record location, reproducible trigger, observed consequence, priority and smallest correction. Distinguish code-only concerns from observed failures. A screenshot does not establish keyboard behavior or accessibility compliance.

When fixes are requested, preserve routes, behavior, component contracts and brand. Use a recoverable source diff; do not overwrite unrelated user work. Revisit the same route, state and viewport after each fix and inspect affected shared-component neighbors. Use existing relevant project checks; do not add a second browser stack. Default to at most two fix-and-check passes, stopping earlier when scoped defects are resolved or further changes add no benefit. Report unresolved or inaccessible checks rather than manufacturing a pass.

Use the browser capability allowed by the host. Observe the DOM before choosing locators; prefer roles/names and deterministic readiness over sleeps or blanket network-idle waits. Live computer actions follow the applicable computer-use instructions.

Return the requested result with concise findings/changes, actual verification coverage and remaining blockers. No external issue creation or publication is implied.

## Provenance

Existing adaptation: [sources](references/sources.md). Added methods: [quality integration](references/quality-provenance.md).

Slide decks (including HTML) route to `presentation-design`; use this skill only for a genuine website/UI or embedded UI task, not as a second presentation pipeline.

For relevant nontrivial work only, see [targeted method](references/v5-state-matrix.md).
