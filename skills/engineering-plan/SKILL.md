---
name: engineering-plan
description: "Plan substantial software features or architectural changes with meaningful unresolved tradeoffs. Excludes routine edits, debugging, learning plans and document-only requests."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Engineering planning

Read the applicable AGENTS.md, relevant code, manifests, tests and existing decisions before proposing architecture. Establish the intended behavior, current behavior, constraints and observable acceptance criteria. Resolve what the workspace already answers before asking questions.

For a genuinely consequential unresolved choice, compare feasible alternatives with costs and recommend one. Ask only for missing decisions that materially change the outcome. When implementation is already authorized, make routine reversible decisions and continue; planning creates no additional approval gate. **Exception for unspecified high-impact architecture or ML training choices:** before silently fixing LR, scheduler, freeze/unfreeze strategy, optimizer regime, data split or comparable structural contracts, use the bounded `grill-me` decision gate described in its `references/implementation-decision-gates.md`. Reuse the existing project config and settled decisions first; ask only for still-open consequential choices, unless the user explicitly delegated choice or requested no questions. Continue on reversible scaffolding while awaiting the decision; do not invent a new training recipe.

Scale the plan to the task. Identify affected files and interfaces, dependencies between steps, compatibility or migration concerns, and the command or observation that verifies each meaningful deliverable. Prefer vertical increments that produce usable behavior. Match project conventions and avoid speculative infrastructure.

## First-principles design checks (conditional)

When a feature introduces a meaningful state model, external input boundary,
retries or concurrent writes, examine these constraints **before** choosing
implementation details:

- Represent important domain states so invalid combinations are impossible or
  rejected at construction. Validate and parse external data at the boundary;
  keep validated internal contracts explicit. Do not rely on type hints alone
  for runtime safety.
- Prefer pure, deterministic core logic where it reduces accidental coupling;
  isolate side effects at adapters. Do not introduce layers merely to satisfy
  an architectural slogan.
- For retryable operations describe idempotency key, commit point, partial
  failure handling and how duplicate events are detected.
- For mutable shared resources identify owner and writer(s); choose single
  writer, coordination or immutable messages deliberately.
- Name an observable acceptance test for each material invariant, including
  crash/retry and concurrency cases when relevant.

Think from the required end-state, but do not redesign a stable local component
for an unrelated small change. None of these checks authorizes new dependencies,
background agents, repository mutation or automatic commits.

Keep small plans in the conversation. Save a standalone design or handoff only when requested or useful for substantial work, following the repository's existing location. Distinguish verified facts, assumptions and open decisions. Check interface consistency and requirement coverage before implementation.

This skill owns design and decomposition, not implementation orchestration. Do not create worktrees, dispatch agents, commit files or require a particular execution framework just because a plan exists. For an already diagnosed bug use its focused repair path instead of starting design discovery.

## Provenance

Adapted for this local Codex installation; see [sources and changes](references/sources.md).

For relevant nontrivial work only, see [targeted method](references/v5-impact-and-sequencing.md).
