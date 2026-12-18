---
name: engineering-review
description: "Review a diff, patch or pull request for actionable correctness, security, data integrity and compatibility defects. Excludes UI-only audits, whole-suite coverage audits and cleanup implementation."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Focused code review

Establish the reviewed base/head or working-tree diff and intended behavior. Read applicable project instructions and decisions. Read every changed hunk and enough surrounding code and callers to assess its effects; explicitly bound coverage when the change is too large to inspect fully.

Prioritize contract violations and realistic failures: authorization, untrusted inputs, data loss, concurrency, resource lifetimes, error paths, serialization, configuration, backward compatibility and migration behavior. Trace findings through actual callers. Distinguish introduced defects from pre-existing issues. Test assertions should protect public behavior and use an independent expected result.

## Domain boundaries and repeatability

For changes involving external input, persistence or concurrent work, inspect
whether malformed states can cross boundaries, whether retries can duplicate
side effects, and who owns mutable state. Check recovery after partial writes
and conflicts between simultaneous actors. Pure business rules and data
validation may deserve stronger tests, but do not demand a redesign without a
concrete fault scenario.

Existing complexity, duplication and mutation reports can guide inspection,
not substitute for demonstrated defects. Do not launch Dryer, Crapper or
Mutator merely because a code-review request was made; their wrappers may
install dependencies or execute project tests. An explicit testing/refactoring
request belongs to the respective specialized workflow.

For each finding provide severity, a tight file/line location, the concrete trigger, consequence and a practical correction. Verify the claim against current code. Separate uncertainty from demonstrated defects. Avoid style preferences, speculative rewrites and repeating the same cause at several locations. Repository conventions override generic heuristics.

A review request is read-only by default. Do not apply findings, update snapshots or commit without an instruction to fix. Local bounded checks can support findings, but inspect effects before running tests that access external systems. End with findings first, then concise coverage and validation limitations; if none were found, say so without claiming defect-free software.

Use one coherent review unless independent reviewers were requested or authorized. The review does not depend on a jury, an external model, or another skill. UI visual/accessibility checks belong to frontend-quality; React details may use react-engineering as a technical reference.

## Provenance

Adapted for this local Codex installation; see [sources and changes](references/sources.md).

For relevant nontrivial work only, see [targeted method](references/v5-impact-review.md).
