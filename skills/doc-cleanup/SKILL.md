---
name: doc-cleanup
description: "Audit or clean Markdown documentation for context rot: stale claims, executed plans, contradictions, dead paths and drifted authorities, especially in agent-required reading. Audit/check requests are read-only; cleanup/fix requests include evidence-backed edits within the authorized scope."
---

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Doc cleanup

Remove context rot from Markdown without erasing load-bearing rules or useful
history. Treat every doc claim as a hypothesis and the repository as evidence.

Work in two passes: diagnose before writing, then follow the requested mode.
For audit/check/review requests, report findings without editing. For cleanup,
fix or improvement requests, continue with evidence-backed edits within the
already authorized scope; do not require a second approval of routine changes.
Ask only for a material unresolved decision, an expansion of scope, or an
action requiring additional authorization. Keep unaffected work moving.
Authorization to edit does not imply authorization to commit.

## 1. Inventory the full scope

Enumerate every in-scope `*.md` file, excluding generated, dependency, VCS, and
user-excluded paths. Record each file's line count and role:

- **entry**: `AGENTS.md`, `CLAUDE.md`, or equivalent
- **required**: an entry doc instructs agents to read it
- **reference**: consulted conditionally
- **historical**: retained for lookup, not current guidance

Follow the reading pointers in every entry doc. Weight findings by reading
frequency: rot in required reading costs more than rot in an archive.

Inventory is complete when every in-scope Markdown file has a role and every
entry-doc reading pointer is accounted for as resolved, dead, or external.

## 2. Diagnose without editing

Read every in-scope doc deeply enough to test it for these rot patterns:

1. **Completed-work logs** — finished checklists, phase logs, implementation
   narratives, post-mortems, and verification transcripts presented as live
   guidance.
2. **Executed plans** — shipped plans still written as intent, including
   superseded analysis and rejected options.
3. **Internal contradictions** — competing values, corrections below stale
   tables, or dated addenda that reverse earlier guidance.
4. **Stale claims** — references to renamed symbols, changed constants, wrong
   line numbers, or work described as unmerged after it landed.
5. **Dead paths** — missing files, obsolete machine paths, moved repositories,
   or removed tools.
6. **Authority drift** — a purported source of truth that no longer matches the
   implemented behavior or a later authoritative decision.

For each suspected hit, capture:

- exact file and line location
- the claim or content at issue
- repository evidence from file lookup, search, configuration, tests, or Git
  history
- confidence and any unresolved ambiguity
- the smallest safe disposition: keep, correct, condense, archive, or banner

Code proves implemented behavior, not necessarily intended behavior. When a doc
may define the intended contract, report the mismatch as unresolved authority
drift unless repository evidence establishes which authority superseded it.

Mark load-bearing content that must survive: hard rules, active decisions,
recurring traps, do-this guidance, and domain vocabulary. A trap remains current
even when the story of discovering it is historical.

Diagnosis is complete when every inventoried file is either represented by at
least one evidence-backed finding or explicitly marked clean, and every factual
finding has been checked against repository evidence.

## 3. Plan changes and follow the requested mode

Present findings from highest to lowest `reading frequency × misdirection risk`.
For each one, show the claim, evidence, consequence, and proposed disposition.
Then give a per-file cleanup plan, list unresolved decisions separately, and
state which load-bearing content will remain.

For audit-only work, return this report and leave the worktree unchanged.
For an authorized cleanup, use this plan to continue directly into editing;
it is reviewable evidence, not a new approval gate. Isolate unresolved authority
choices instead of silently deciding them or blocking unrelated corrections.

Planning is complete when the evidence and intended disposition of each finding
are clear enough to review without additional investigation.

## 4. Execute the authorized cleanup

Re-check each factual claim immediately before writing it. Apply only changes
within the authorized scope, using this per-file playbook:

- **Archive history that must remain conveniently discoverable.** Put a verbatim
  copy or clearly bounded extract in `docs/archive/` with a collision-resistant
  source-and-date name. Record its source path and Git blob or content hash in
  the cleanup report or a sidecar manifest, leaving verbatim content untouched.
  Verify a full-file archive against the captured pre-edit source; verify an
  extract against its recorded source bounds. Git history alone is sufficient
  when discoverability does not justify a live archive.
- **Rewrite live guidance as current facts.** Add a short archive pointer when
  one was created. Derive every retained factual claim from current evidence,
  rather than carrying it forward unchecked.
- **Point to authorities.** Name the owning schema, configuration, or source file
  instead of duplicating volatile values.
- **Condense completed work.** Replace finished checklists with a short outcome;
  preserve open items in their original wording.
- **Preserve traps.** Turn recurring gotchas into short imperative guidance
  before moving their historical narrative.
- **Banner unresolved drift.** State the mismatch and the currently operative
  authority; avoid silently rewriting a contract whose ownership is unclear.
- **Repair entry docs.** Fix dead reading pointers and stale feature claims, and
  keep the required-reading set minimal.

Execution is complete when every in-scope finding has a corresponding diff or a
documented reason no change was needed, and every retained factual claim touched
by the rewrite has fresh evidence.

## 5. Verify and hand off

Verify that:

- every relative link in each touched file resolves
- full-file archives match their captured pre-edit sources byte-for-byte, and
  extracts match their recorded source bounds
- load-bearing content identified during diagnosis survives in live guidance
- the diff contains only authorized Markdown changes
- no new contradiction was introduced across touched docs

Report the changed files, archive mappings, corrected contradictions, unresolved
authority decisions, and verification performed. Offer a docs-only commit with a
specific message; create it only when the user authorizes the commit.

The cleanup is complete when every in-scope finding is accounted for, all checks
pass, and the user has a reviewable diff plus any remaining decisions.

For relevant nontrivial work only, see [targeted method](references/v5-drift-detection.md).

Source comparison: [aka-luan/doc-cleanup](https://github.com/aka-luan/doc-cleanup/blob/69dcb9528cde90218a95015df85f29e8ce8ac0af/skills/doc-cleanup/SKILL.md), [MIT](LICENSE). Local routing and drift checks. The original import revision is unknown.
