---
name: handoff
description: "Produce a continuation brief for a fresh agent or session when the user asks for a handoff."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# handoff

Summarize the objective, relevant constraints and decisions, completed work, verification, active blockers and the first concrete next step. Reference existing specs, diffs and logs by path instead of copying them. Include the skills the next agent should use when known. Redact secrets and unnecessary personal data. Write to the requested destination or an OS temporary file and return its path.

Adapted for Codex from [mattpocock/skills](https://github.com/mattpocock/skills). Source revision: "4ae2317ddb22b046e26455e4f9c9b3aaaf62212d".

For relevant nontrivial work only, see [targeted method](references/v5-checkpoint-contract.md).
