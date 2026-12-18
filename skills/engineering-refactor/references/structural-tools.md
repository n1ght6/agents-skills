# Refactoring tool inventory and decision rules

Sources (reviewed 2026-11-28):
- https://github.com/unclebob/dryer
- https://github.com/unclebob/crapper
- https://github.com/unclebob/mutator
- https://github.com/unclebob/ub-mode

Do not adopt all of `ub-mode` as a global policy; keep authorization and
scope controls of the local skills.

| Tool | Why it helps | When to use | Important risks |
|---|---|---|---|
| Existing tests / pytest / project's tests | Preserve behavior, catch regressions | Before and after modifications | Tests may write data or call APIs; inspect before execution |
| Formatter/linter/type-checker (existing) | Mechanical validity | In-scope changed files | Autofix can modify unrelated code; prefer check mode |
| **Dryer** | Find structural similarity across functions/methods | Heavy: proportionate assessment if already available; targeted: only if already installed and useful; opportunistic: never required | Launcher bootstraps `.venv`, writes `.metrics/dry.edn`; not an auto-fixer |
| **Crapper** | Complexity × coverage ranking | Complex changed functions, especially heavy refactor | Can run coverage tests, auto-install npm/Rust tools, execute shell command; disable unattended bootstrap |
| **Mutator** | Check whether tests detect defects | Critical deterministic algorithms with safe, isolated test suite | Runs code/tests; overlays/worktrees and external side effects possible; never use with live secrets |
| git diff/status | Audit changed scope | All refactor scopes | Never auto-push/commit, reset unrelated work or delete worktrees |

## Dryer details

Scans: Clojure, Java, Go, TypeScript, Rust, Python, Swift. Default similarity
threshold 0.82 is a candidate cutoff, not a quality grade. Normalize syntax,
then ask whether sharing an abstraction actually improves maintenance. For
Python functions and methods, nested functions are excluded by upstream.
Use **literal source directory arguments**, e.g. `./dryer src/feature`;
validate `--changed` against actual Git state if used. Output:
stdout and `.metrics/dry.edn` (overwritten after each successful run).

Read [installation and verified path procedure](dryer-installation.md). Do not
execute the upstream launcher before its bootstrap has been explicitly reviewed.
Use `scripts/tool_registry.py status` to resolve the recorded installation.

## Crapper details

Computes a CRAP score from cyclomatic complexity plus test coverage. High score
suggests hard-to-maintain *and* poorly tested code; it does **not** prove a bug.
Reuse existing coverage artifacts. Its `runners.py` can invoke project tests,
install `@vitest/coverage-v8`/`cargo-llvm-cov`, delete generated reports and
run user-provided `--coverage-command` strings with `shell=True`. Avoid direct
execution unless command effects and generated paths have been reviewed.
For plain refactoring, choose the project's existing complexity checker when
safer. No mandatory universal score threshold.

## Mutator details

Mutation testing asks whether representative corrupted implementations are
caught by tests, not just whether lines execute. Runs project code with
potential side effects, may create overlay directories and result snapshots.
Use smallest reliable test subset in a no-network disposable environment;
cap workers and runtime, verify baseline then analyze surviving mutants and
false positives. Do not install/execute automatically in production or on
untrusted test suites.

## Workflow by mode

1. **Opportunistic**: test/diff/formatter where appropriate, small local change.
2. **Targeted**: baseline → existing Dryer if helpful → semantic duplication
   review → refactor → regression tests. No installer.
3. **Heavy**: baseline + scope map → verified existing Dryer or separately approved inspected install →
   in-scope Dryer scan → optional Crapper/mutation checks selected by risk →
   staged changes → focused and relevant broad tests → independent diff review.

All tools remain subordinate to the user's explicit task, runtime permissions
and security constraints. A missing check is reported rather than fabricated.
