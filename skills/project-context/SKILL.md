---
name: project-context
description: "Internal context indexing method for repeated exploration, project facts, run/artifact references and handoffs; no indexing every repository automatically."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.

# project-context

Run only the procedure the caller selected. Return the evidence, what remains unverified, and when to stop or escalate. Stay within the caller’s scope; do not select or start another owner.

Prefer existing README, symbols, ADR, DVC, MLflow and Git. Only build a small index if recurring discovery cost justifies it and workspace writes are authorized. Index paths/symbols, source revision or content hash, last verified and stale status; avoid copying file contents and logs. Verify facts on retrieval, especially dirty trees and external artifacts. Optional `scripts/index_paths.py ROOT --limit N` reads Git tracked paths only; output compact JSON, no file writes. Index does not cover untracked/remote files. Use handoff for task checkpoints. Keep private secrets and raw data out of index. No automatic vector DB or filesystem crawler.
