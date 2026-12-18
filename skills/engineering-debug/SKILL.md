---
name: engineering-debug
description: "Investigate and repair observed software bugs, failing tests, build errors or runtime regressions. Excludes new features, speculative audits and pure test authoring."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Evidence-driven debugging

Capture the expected and observed behavior, exact error and relevant environment. Reproduce with the smallest useful input. Inspect recent changes and compare a working path with the failing path. If reproduction is intermittent, collect bounded observations instead of guessing.

Trace incorrect data back across component boundaries to its origin. Check configuration propagation, units, serialization, timing and ownership where relevant. Instrument narrowly and redact credentials and sensitive payloads; do not dump environments or full production data.

State a hypothesis that a check could disprove, and test one variable at a time. A workaround that stops the symptom is not necessarily proof of the cause. If hypotheses keep failing, examine the assumptions and architecture rather than stacking speculative patches. Investigate independently; ask only when a material user decision or unavailable evidence is needed.

**Illustrative recovery:** If two fixes to a parsing function leave the same failure, verify the input reaching the parser. The actual defect may be in serialization or configuration before the function. Preserve the ability to revert speculative changes.

## Challenge the premise after repeated failed fixes

If two attempted fixes that depend on the same assumption fail the relevant
reproduction or test, articulate the assumption and test its opposite before
trying another patch. Trace ownership of state, lifetime, concurrency, boundary
contracts, retry behavior and configuration as plausible causes. Do not force
an arbitrary attempt count when new decisive evidence already invalidates the
premise. Preserve rollback of speculative edits and avoid parallel unverified
fixes.

Repair the smallest source of the defect while preserving unrelated behavior. Add a focused regression test when it gives durable protection; prefer a demonstrated failing reproduction before the fix. A configuration or visual change may instead need a direct behavioral check. Do not introduce a framework merely to satisfy a test ritual.

Re-run the original reproduction and relevant existing checks against the final files. Read output and exit status. Report the cause, change, actual verification and remaining limitations. A passing linter alone does not prove the bug is fixed. No mandatory TDD dependency, automatic commit or fixed-count escalation.

## Provenance

Adapted for this local Codex installation; see [sources and changes](references/sources.md).

For relevant nontrivial work only, see [targeted method](references/v5-diagnostic-methods.md).
