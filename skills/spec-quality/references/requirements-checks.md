# Observable requirements

Trace important requirements to an outcome and identify their actor, trigger, preconditions, input/output, state transition and acceptance condition. Vague words such as fast, intuitive or robust need context or a decision; do not invent measurable thresholds merely to remove vagueness.

Select relevant empty/partial states, invalid input, authorization failure, retries, concurrency, timeout, localization, accessibility, recovery and migration cases. Check ownership, integration contracts and dependencies where the actual system needs them. Do not require every checklist item in every PRD.

Check agreement across requirements, glossary, diagrams, examples and acceptance criteria. Use code only to establish current behavior, not to silently overrule an intended contract. Preserve layer fidelity: PRD describes user value/behavior, functional spec observable system behavior, technical spec implementation constraints.

Findings should include requirement/section, evidence of ambiguity or contradiction, likely harm, minimal correction and whether a decision is needed. Edited specs retain stable IDs and before/after traceability. A document can be clearer while still awaiting an essential product decision; report that state honestly.
