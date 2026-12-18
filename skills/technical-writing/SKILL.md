---
name: technical-writing
description: "Write, review and improve repository documentation, API guides, architecture explanations or technical handoffs grounded in actual code. Excludes Office/PDF file production, research-only requests and implementation planning."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Documentation grounded in code

Identify the audience and the decision or task the document supports. Read the relevant implementation, configuration, existing docs and project terminology. Trace a representative flow from its entry point through important boundaries. Describe verified behavior with paths or source links; label assumptions and unanswered questions.

For a repository overview explain purpose, how to run and test it, major units, a representative data/control flow, configuration names and where a newcomer should read next. Scale detail to the request. Never publish secret values, token-bearing remote URLs or full sensitive configuration.

For API or operating guides use working examples tied to current interfaces. Check commands and links where practical. Preserve non-obvious safety constraints and distinguish current behavior from intended future work. Avoid describing all files or restating signatures when a concise task-oriented explanation is clearer.

For a handoff distinguish verified state, user decisions, pending work and historical advice. Give the next operator enough evidence to resume without replaying the conversation. Review the draft as a new reader: can they complete the stated task, and which claimed step lacks support?

Draft from available evidence and iterate without a compulsory questionnaire, design approval or reader-agent gate. Match the existing documentation location. Use the available document/PDF/presentation skill for actual file-format authoring; this skill owns technical content, not layout or rendering. A short code explanation needs only a direct answer.

## Review and improve existing documentation

For a review/check request, report localized findings without editing. For improvement or a bare invocation with existing technical documentation, diagnose, revise within scope and check the result. Read [documentation quality](references/documentation-quality.md). General reports/memos belong to document-quality; requirement readiness to spec-quality; source freshness/context rot to doc-cleanup. Do not duplicate their full workflows.

## Provenance

Adapted for this local Codex installation; see [sources and changes](references/sources.md).

Added methods: [quality integration](references/quality-provenance.md).

For relevant nontrivial work only, see [targeted method](references/v5-executable-examples.md).
