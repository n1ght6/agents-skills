---
name: cost-aware-delegation
description: "Internal method for selecting economical subagents for bounded context-heavy work; explicit delegation requests or owner selects when justified."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.

# cost-aware-delegation

## Decide whether to delegate
First check whether a deterministic tool or existing context can solve the problem. Delegate broad search, document extraction, bounded implementation or independent verification only when the expected savings on frontier-model work exceed the cost of briefing, context transfer, review and possible rework.

- Good candidate: compare exported configurations from 20 MLflow runs and return the differing parameters with their run IDs.
- Poor candidate: a small change you already understand, a trivial command, ambiguous architecture, tightly coupled reasoning, shared-file writes, work harder to verify than to do, or waiting for one external process.

## Assign and verify
Choose the cheapest configured agent capable of the task (for example, Luna low/medium if actually available). Do not silently switch to a more expensive model. Start with one worker; run workers in parallel only for independent scopes. No recursive delegation. The parent keeps decisions, and the existing global policy/config governs model, permissions and limits; do not change them here.

Give the worker the objective, paths and allowed actions, expected evidence, acceptance checks and stop/escalation conditions. Wait through the native mechanism rather than repeating the worker’s search. Request concise facts, paths and test results, not full logs. Reading a sibling skill is not delegation.

When a cheaper worker needs more procedural detail, attach [worker contract](references/worker-procedure.md) plus relevant exact command/fixture. Main model retains scope, applicability and verification. Do not duplicate every skill per model.

Use only roles actually available and permitted on the destination. Named agents in references are examples.
