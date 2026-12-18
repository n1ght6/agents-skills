---
name: engineering-tests
description: "Write meaningful example-based or property-based tests, review test properties and generators, audit missing behavioral coverage, or perform explicitly requested regression verification. Excludes finding an unknown bug cause, ordinary diff review and browser-only UI QA."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Behavioral tests and verification

Select the requested mode: author tests, audit coverage, or verify an existing change. Reuse the project's runners, fixtures, scripts and CI conventions. Inspect side effects before executing suites. Do not require permission for routine test choices already covered by the request.

## Author tests

Test through public interfaces at the lowest level that detects the real failure: unit for isolated logic, integration for wiring and durable contracts, E2E for critical full flows. Derive expected values from a specification, independently worked example or known-good fixture, never by repeating the implementation. Cover the realistic boundary or failure that motivates each case. Mock external nondeterminism rather than internal details.

For requested TDD, or a bug where test-first is useful, work one behavior at a time: demonstrate a meaningful failure, implement the minimum, verify success, then refactor while green. Distinguish an intended assertion failure from a broken test setup. Do not bulk-write imagined tests. Where practical show that a representative defect causes the regression test to fail using an isolated copy, without reverting someone else's work.

## Property-based testing

Use generated inputs when a contract defines a useful relation across an input domain: conversion roundtrips, normalization stability, geometry invariants, state transitions or comparison with an independent oracle. Start with the property and the defect it could expose; keep example tests for concrete regressions and behavior without a useful general property. A roundtrip alone can pass when both directions share a bug, so retain independently known cases. For example, a transform and its inverse may both swap x and y; their roundtrip passes, while a known non-square image fixture exposes the error.

For property authoring, review or failure interpretation, read [property-based testing](references/property-based-testing.md). Reuse the project's library and test profiles. Adding a testing technique does not authorize production refactoring or an unrelated dependency migration.

## Mutation testing (conditional quality gate)

A coverage percentage alone does not establish whether assertions catch defects.
For explicitly requested mutation testing, a test-adequacy audit, or an
especially consequential deterministic algorithm, consider a bounded mutation
pass after ordinary tests pass. Prefer existing project-supported mutation
frameworks. The optional `unclebob/mutator` is **not** a required dependency.

Before any run, read [tool safety and evaluation](references/mutation-tool-safety.md).
Its test commands execute project code; workers create overlays and snapshot
files. Never invoke it against production hosts, real credentials, external
services or data-changing tests. For untrusted projects or suites with unclear
side effects, do static planning only. With an already-reviewed installation
and an isolated no-network environment, start with one targeted module,
`--scan` or the smallest test command, cap workers and time, and verify a clean
baseline. Classify survivors, uncovered sites, equivalent/invalid mutations,
compilation failures and tooling errors separately. Do not automatically
rewrite production code or delete code because a tool calls it uncovered.
If the tool is absent, do not download or install it implicitly; state that the
optional check was not run. The user's requested task remains the priority.

## Audit coverage

Read source and what tests actually call, runner discovery globs, skips and CI execution. Report missing behaviors ranked by consequence, with code location, current protection and proposed tripwire. A coverage percentage or test filename is not proof. Audit mode does not silently author tests or change snapshots.

## Verify

Run the checks appropriate to changed behavior plus required project checks against the final files. Read full relevant output and exit codes. Distinguish pass, fail and not run; distinguish known baseline failures from new failures only when evidence supports it. Report commands and limitations accurately. Do not repeatedly rerun unchanged passing suites or claim a build from lint alone.

Do not create tests merely for reversible low-impact edits or mirror implementation details. Browser-only visual/interaction QA belongs to frontend-quality. This skill owns deliberate testing work; other tasks need only their proportionate validation, not a compulsory full test workflow.

## Provenance

Adapted for this local Codex installation; see [sources and changes](references/sources.md).

For relevant nontrivial work only, see [targeted method](references/v5-advanced-testing.md).

Only use approved tools already verified on this host.
