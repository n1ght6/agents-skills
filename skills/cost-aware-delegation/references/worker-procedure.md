# Compact worker contract (for cheaper models)
Only attach when delegating a bounded task; not a new workflow. The parent supplies the objective, exact paths and allowed writes, project versions, the relevant method, acceptance check and required evidence. Do not copy the full conversation by default. For example, ask a worker to inspect specified run exports, list missing or differing control fields and return the exact JSON paths; do not authorize training or editing those exports.
1. Confirm required input/format/permissions before acting; if absent, return INCONCLUSIVE and missing facts.
2. Use deterministic commands first, limited to scope; record actual commands, exit codes, key outputs and references.
3. Perform assigned change only; run named verification. Do not self-authorize dependencies, training, data changes or extra agents.
4. Return scoped status PASS/FINDINGS/ERROR/INCONCLUSIVE/NOT RUN, checked counts, limitations, changed paths and concise evidence. One bounded correction if safe; otherwise escalate. Never treat zero inputs or exit 0 alone as proof. Parent verifies and writes any useful lesson; worker sends candidate only.
