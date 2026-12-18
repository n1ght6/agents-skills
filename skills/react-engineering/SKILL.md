---
name: react-engineering
description: "Implement or improve React/Next.js rendering performance, data fetching and reusable component APIs. Excludes visual design, browser QA, generic backend code and introducing React into another stack."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# React implementation and performance

Inspect installed React/Next.js versions, router mode, existing components, measurements and constraints. Do not apply React 19 or framework-specific APIs to unsupported versions. Keep the incumbent architecture unless the task calls for changing it.

Prioritize independent async work, data-fetch waterfalls, unnecessary serialization, bundle cost and server/client boundaries before micro-optimizations. Preserve authorization, request isolation and cache correctness. A cross-request cache needs safe scoping, bounds and invalidation; a performance hint is never permission to leak user data.

For reusable component APIs prefer cohesive composition to proliferating boolean modes when it reduces complexity. Keep simple components simple. Separate state ownership from reusable rendering where warranted, and use the project's established patterns. Avoid gratuitous memoization and new dependencies for a guideline alone.

Read only relevant rules from [performance rules](references/performance/rules) or [composition rules](references/composition/rules). Their indexes are [performance](references/performance/index.md) and [composition](references/composition/index.md). These are pinned upstream technical references, not a mandatory all-project workflow. Validate version-sensitive advice against current primary documentation. In particular, treat forwardRef/ref and use/useContext changes as separate APIs, not interchangeable substitutions.

Verify behavior with the existing checks; use profiling or before/after measurements for performance claims. State when an optimization is inferred rather than measured. Visual aesthetics, accessibility audit and browser QA belong to frontend-quality. Keep the chosen site workflow for build and deployment.

## Provenance

Adapted for this local Codex installation; see [sources and changes](references/sources.md).

For relevant nontrivial work only, see [targeted method](references/v5-profile-first.md).
