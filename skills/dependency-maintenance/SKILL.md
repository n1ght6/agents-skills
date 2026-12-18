---
name: dependency-maintenance
description: "Upgrade existing software dependencies or remediate a concrete dependency advisory using version-specific migration guidance. Excludes general code cleanup, new feature dependencies and unsolicited package audits."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Controlled dependency upgrades

Inventory declared and resolved versions, lockfiles, runtime constraints and the reason for the requested update. Confirm relevant release notes, migration guidance and advisories from primary sources. Match the actual ecosystem and installed version; do not assume latest is compatible or that a minor version is harmless.

Choose the smallest supported target satisfying the request. Group tightly coupled packages together and isolate unrelated majors. Order dependent workspace migrations so consumers can be checked against changed providers. Keep lockfile and manifest changes consistent using the incumbent package manager.

Apply required API and configuration migrations, then search for remaining usages of removed APIs. Preserve repository conventions and unrelated edits. Do not automatically add dependencies, change package managers, regenerate unrelated lockfiles or modify production data. A new runtime dependency may need a user decision when not implied by the requested outcome.

Run the package's tests, type/build checks and a relevant runtime smoke test. Report exact before/after versions, migration changes, verification and known compatibility limits. Keep changes easy to revert, but do not commit or revert automatically. Avoid arbitrary release-age waiting periods; evaluate current evidence and the project's policy instead.

## Provenance

Adapted for this local Codex installation; see [sources and changes](references/sources.md).

For relevant nontrivial work only, see [targeted method](references/v5-supply-chain.md).
