---
name: engineering-workflow
description: "Implement, design, debug, review or test software changes; route engineering tasks (код, баг, тесты, архитектура, рефакторинг). Excludes ML/CV, visual UI, document and skill-package primary tasks."
---
# engineering-workflow

Stay responsible for the requested result. Handle routine tasks directly. For other tasks, read only the needed sibling `SKILL.md` (resolve its path from this skill directory) and relevant references. This is a file read, not a new agent. Use cross-domain method references without starting another owner. User scope, security rules and installed project versions override generic advice. Use cost-aware-delegation only when actual delegation pays off.

| Intent | Selected procedure |
|---|---|
| New substantial feature | engineering-plan; domain-modeling or spec-quality if unresolved contract |
| Reproducible fault | engineering-debug; regression check via engineering-tests when useful |
| Behavior-preserving simplification | engineering-refactor |
| Review only | engineering-review, no writes |
| Tests or coverage | engineering-tests |
| Dependency update | dependency-maintenance |
| Architectural uncertainty | grill-me only for consequential unresolved decisions; prototype only if evidence needed |
| Code-grounded docs | technical-writing |
| Measured slowness | performance-engineering |

Before editing, identify the smallest acceptance check that would demonstrate the requested behavior. Inspect the actual code, make a bounded change and run the checks appropriate to it. Do not require TDD, a full plan, a review agent or unrelated cleanup for every change. When a change crosses component boundaries, inspect affected callers and their contracts; read [impact methods](references/impact.md) only for nonlocal changes.

**Example:** For a reproducible API bug, inspect the failing path and run a focused regression check. Do not refactor the whole service or alter its response schema unless the requested fix requires it.

## Before work and at completion
Before substantive work, retrieve up to three matching verified records from an existing relevant, authorized lesson journal. Check scope and versions; skip unrelated journals.

At completion, check the requested result. Report PASS / FINDINGS / ERROR / INCONCLUSIVE / NOT RUN, coverage and limits; a successful command does not prove the whole result. Apply the checkpoint in sibling `engineering-lessons/SKILL.md` yourself. Save only useful evidence-backed observations or compact task outcomes in an existing authorized project journal. Never invent task history, pass off examples as observations, create a journal for trivial work or automatically change global rules.
