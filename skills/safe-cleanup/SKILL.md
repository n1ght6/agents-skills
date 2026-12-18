---
name: safe-cleanup
description: Prepare and carry out an authorized, path-specific cleanup of project files or temporary workspaces from a reviewed inventory. Use when the user asks to archive, move, or remove project resources.
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Safe cleanup

Start from the evidence in the workspace audit and the project's retention policy. Present exact host and paths, actions, surviving copies, recovery evidence, and estimated reclaimable space. Use the user's authorization for the concrete scope. Obtain approval for the exact batch when the governing cleanup plan requires it.

- Retain protected, active, and unresolved entries. Before each operation check the canonical path, parents, current identity, expected digest, surviving copy, and consumers. A changed or inaccessible entry goes back to review. Use platform-native operations with literal paths.
- For an archive, verify metadata, bytes, and restoration before removing the original. A same-volume move can make an action reversible and frees zero bytes. Prefer small batches and preserve progress in a journal outside the affected paths.
- For Git worktrees, check the registration, changes including ignored files, locks, process ownership, and exact commit recovery. Use the Git operation for that worktree. Repository-wide maintenance requires its own scope.
- After each batch verify retained copies and changed paths. Record the action result, any skips, recovery location, and measured change in free space. Shared artifact stores and production follow their own retention procedures.

For relevant nontrivial work only, see [targeted method](references/v5-recoverability.md).
