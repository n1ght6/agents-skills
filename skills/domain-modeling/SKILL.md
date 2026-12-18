---
name: domain-modeling
description: "Resolve project vocabulary and domain boundaries and capture them in a glossary or ADR when that is the requested deliverable."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# domain-modeling

Read the existing glossary, ADRs and code that represents the disputed concepts. Use concrete examples and edge cases to separate overloaded terms and clarify relationships. Record canonical names and definitions without implementation details. Record consequential settled choices and their tradeoffs in the repo's ADR format. Prefer existing locations, otherwise use GLOSSARY.md and docs/adr. Update only after the terms or choices are settled. Link existing decisions instead of duplicating them.

## Domain invariants (when needed)

For each disputed model concept, record allowed states, impossible states,
transitions, and ownership of the underlying data. Use concrete positive and
negative examples to expose accidental combinations, nullable-field ambiguity,
invalid units or state transitions. When design decisions are requested,
recommend construction-time validation or explicit state variants over many
contradictory flags, but acknowledge trade-offs and compatibility constraints.
Do not modify implementation solely because a glossary or ADR was requested.

Adapted for Codex from [mattpocock/skills](https://github.com/mattpocock/skills). Source revision: "4ae2317ddb22b046e26455e4f9c9b3aaaf62212d".

For relevant nontrivial work only, see [targeted method](references/v5-state-contracts.md).
