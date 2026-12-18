---
name: spec-quality
description: "Review and improve existing PRDs, requirements, technical specifications and acceptance criteria for traceability, testability, contradictions and relevant edge cases. Review/audit requests are read-only; improvements preserve settled product decisions and stable requirement IDs. Not feature implementation or a replacement for engineering-plan."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Requirements quality

Determine artifact type, stage, audience, intended outcome, known constraints and source of truth. Inspect supplied requirements and relevant existing interfaces before inventing gaps. An exploratory PRD needs different precision from a frozen technical contract.

A review/check request returns findings without editing. For improvement or a bare invocation with a spec, fix unambiguous defects in a copy or recoverable source diff, keep IDs stable and recheck. Product choices, missing thresholds, scope changes and unsettled interface behavior remain explicit questions; never fill them in as approved requirements. New feature planning belongs to engineering-plan, vocabulary/ADRs to domain-modeling when requested, general document clarity to document-quality.

Read [requirements checks](references/requirements-checks.md). Map requirements to the user/business outcome and observable acceptance. Ask whether an engineer and QA could derive the same pass/fail test without another decision. Cite exact requirements and contradictions, distinguish intentionally excluded cases from omissions, and prioritize likely implementation/testing harm over editorial polish.

For safe revisions clarify actors, triggers, conditions and wording using established evidence. Preserve MUST/MAY distinctions, negative conditions, exceptions, security constraints and traceability. Show proposed unresolved alternatives separately; do not turn an assumed latency, deadline or retry policy into a requirement.

After edits compare requirement meaning and ID mappings, check dependent examples/interfaces/criteria for agreement and rerun the testability question. Default to at most two fix/check passes, stopping earlier when resolved or blocked on evidence/decisions. This is a document-level readiness check, not a claim that implementation tests ran or the product meets the spec.

Return the requested review or revision, a compact requirement -> outcome -> acceptance/gap map, important changes and decision questions. Readiness is conditional on actually inspected evidence. No implementation, migration, issue creation or publication is implied.

[Provenance and license](references/quality-provenance.md).

For relevant nontrivial work only, see [targeted method](references/v5-traceability.md).
