---
name: scientific-research
description: "Find and synthesize scientific literature, compare methods/benchmarks or formulate research hypotheses, especially ML/CV research. Not ordinary short factual lookup."
---
# scientific-research

Stay responsible for the requested result. Handle routine tasks directly. For other tasks, read only the needed sibling `SKILL.md` (resolve its path from this skill directory) and relevant references. This is a file read, not a new agent. Use cross-domain method references without starting another owner. User scope, security rules and installed project versions override generic advice. Use cost-aware-delegation only when actual delegation pays off.

1. Define the research question, inclusion criteria and variables to compare.
2. Search primary papers, official documentation, code and versioned benchmarks. For each relevant result, record title, date/version, URL, exact evidence, population/task and limitations. Never fabricate citations.
3. Compare results under the same split, evaluator, hardware and compute budget when possible. Mark results that cannot be compared. Report negative results and conflicting evidence. Use evidence-quality for claims that need auditing; use hf-cli only for actual Hub operations.
4. Separate the authors’ measured result from your proposed application. Turn promising methods into testable hypotheses; do not automatically run experiments. When the main deliverable is a deck or document, provide the evidence packet to that owner rather than starting a second authoring workflow.

**Example:** If two OBB papers report AP on different dataset splits or evaluator versions, show the conditions separately; do not rank their methods as though they used the same protocol.

## Before work and at completion
Before substantive work, retrieve up to three matching verified records from an existing relevant, authorized lesson journal. Check scope and versions; skip unrelated journals.

At completion, check the requested result. Report PASS / FINDINGS / ERROR / INCONCLUSIVE / NOT RUN, coverage and limits; a successful command does not prove the whole result. Apply the checkpoint in sibling `engineering-lessons/SKILL.md` yourself. Save only useful evidence-backed observations or compact task outcomes in an existing authorized project journal. Never invent task history, pass off examples as observations, create a journal for trivial work or automatically change global rules.
