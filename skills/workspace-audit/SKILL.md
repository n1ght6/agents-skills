---
name: workspace-audit
description: Inventory explicitly scoped local or SSH project workspaces, find duplicate file candidates, or audit ownership of temporary project resources. Use for read-only filesystem and dependency review before proposing cleanup.
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Workspace audit

Start with the project's own scope and retention instructions. Record the host, canonical roots, exclusions, and gaps in visibility. Use the project's inventory command if available. Capture filesystem identity, size, links, allocation where available, and errors in a JSONL manifest. Keep the manifest in task scratch and exclude it from the scan.

- Record symlinks, junctions, mount boundaries, and ownership without traversing outside the selected roots. Keep credentials, other users' files, and unrelated machine state outside the review.
- Group regular files by size before hashing promising groups. Verify exact duplicates with full hashes. Count each inode once, and report allocation as unknown when hardlinks, shared extents, or filesystem details prevent a reliable estimate.
- Check Git status and history, ignored and untracked data, active jobs, CLI entrypoints, dynamic imports, configurations, and external callers before assigning a disposition. A timestamp or missing import is weak evidence. Record unresolved ownership or consumers as unknown.
- Record task-created worktrees and scratch with owner, canonical path, task or commit, and disposition at handoff. Keep inherited or shared resources out of task teardown.
- For artifacts in a project-managed store, use the project's recovery procedure and record its evidence. Hand a reviewable manifest to `safe-cleanup` for any proposed mutations.

For relevant nontrivial work only, see [targeted method](references/v5-ml-artifacts.md).
