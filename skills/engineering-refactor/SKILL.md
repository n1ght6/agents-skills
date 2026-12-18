---
name: engineering-refactor
description: "Perform requested behavior-preserving code cleanup, simplification or structural refactoring. Excludes feature changes, bug diagnosis, dependency upgrades and review-only requests. Heavy/total refactoring of a project or module permits proportionate tool assessment; missing tools need separate approval; ordinary implementation may use proportionate cleanup without mandatory tools."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Preserve behavior while simplifying code

Bound the requested scope. Read local conventions, callers, contracts and tests before editing. Establish observable behavior and compatibility constraints. Identify a concrete maintenance cost before changing structure; novelty or an AI-like appearance is not evidence of a defect.

Prefer small cohesive changes: remove demonstrably unused code, simplify redundant branches, clarify misleading names, consolidate actual duplication, or remove an abstraction that obscures its only use. Before deletion check imports, dynamic registration, reflection, configuration, public exports and external consumers. If you cannot establish that a symbol is unused, report it as a candidate, not as safe to delete. For example, a class absent from static imports may still be loaded through a plugin registry.

For comments, retain non-obvious reasons, domain invariants, safety constraints, licensing and operational warnings. Remove narration only when it adds no information. Verify stale comments against behavior before correcting them. No blanket comment length limits or language/punctuation purification.

Do not alter error behavior, public signatures, wire formats, thresholds, units or side effects under a cleanup label. Separate discovered functional defects from the authorized refactor. Preserve existing user changes. Use the project's formatter for formatting and avoid unrelated churn.

## Three scopes: opportunistic / targeted / heavy

**A. Ordinary implementation / code build / bugfix:** this skill is not a
mandatory new workflow. If simplification or duplication is clearly in scope,
use judgment and proportionate project-native tools; do not automatically
install Dryer, Crapper or Mutator. Never expand a feature change into a
repository-wide refactor without explicit authorization.

**B. Explicit targeted refactor:** «сделай рефакторинг», «улучши текущую структуру
кода», «устрани дублирование», or a comparably unambiguous request. Inspect
contracts and duplication; use an **already available, trusted Dryer** if
there are meaningful structural candidates. If absent, perform manual
inspection; **do not install** it in this mode. Prefer narrow scope.

**C. Explicit heavy / total refactor:** «жёсткий рефакторинг», «нужен тотальный
рефакторинг», «надо сделать рефакторинг проекта/модуля», «полный рефакторинг
модуля» or an unambiguous equivalent. Use proportionate [structural tools](references/structural-tools.md). Run a scoped Dryer assessment only if installed, trusted, compatible and useful. If absent, use available static tools or propose pinned local installation with its costs and side effects; obtain explicit approval before installation, network access as required by host policy, or bootstrap execution. A heavy-refactor request is not installation permission. See [bootstrap guidance](references/dryer-installation.md). Record verified paths via [registry helper](scripts/tool_registry.py) only after actual verification.

### Tools: selection and expected use

- **Project-native tests / characterization fixtures:** before and after
  behavior-preserving edits; record baseline and final outcomes.
- **Formatter/linter/type-checker:** only the existing project stack to detect
  mechanical breakage, not to churn unrelated files.
- **Dryer:** identify structural duplicate candidates; output is not a command
  to merge; inspect semantics, independent evolution and abstraction cost.
- **Crapper or existing coverage+complexity tooling:** optional on complex or
  poorly protected changed functions; CRAP is a prioritization metric, not a
  universal `<10` requirement; prefer existing coverage reports, never silently
  run third-party coverage installation.
- **Mutator / existing mutation framework:** opt in for high-risk deterministic
  logic where tests may be weak; only isolated, side-effect-free runs after
  reviewing test commands, never automatic production/remote tests.
- **git diff/status and dependency checks:** inspect changed scope, untracked
  work and compatibility, no auto commit/push/worktree deletion.

Dryer may write `.metrics/dry.edn` under the working directory; keep its report
in an approved scratch working copy where practical and do not overwrite
valuable metrics. Tool output is evidence to evaluate, not a hard gate. After
modifications run scoped behavior checks; report tool versions and findings,
what changed, any skipped checks and remaining risks.

Run focused behavior checks and required project validation. Use characterization tests when they materially protect a risky legacy refactor; do not fossilize known bugs without explaining the contract. Report the simplification, evidence and any unresolved risk. Review-only requests use engineering-review and make no edits.

## Provenance

Adapted for this local Codex installation; see [sources and changes](references/sources.md).

For relevant nontrivial work only, see [targeted method](references/v5-architecture-check.md).
