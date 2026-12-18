---
name: skill-maintenance
description: "Audit, create, improve, migrate or install agent skills and global agent policies; skill quality, security and compatibility. Excludes ordinary task execution."
---
# skill-maintenance

Stay responsible for the requested result. Handle routine tasks directly. For other tasks, read only the needed sibling `SKILL.md` (resolve its path from this skill directory) and relevant references. This is a file read, not a new agent. Use cross-domain method references without starting another owner. User scope, security rules and installed project versions override generic advice. Use cost-aware-delegation only when actual delegation pays off.

## Audit and improve the collection
Inventory the existing capabilities and overlaps. Read [research and design rules](references/research.md). Keep one owner per primary task, narrow procedures, explicit paths and optional references. Add executable, verified tools only when they help the task. Check the target harness version and supported metadata; do not invent schema.

Use skill-security-auditor for third-party or risky tools, and engineering-tests for package checks. Preserve user data, original licenses, provenance and rollback. Check changed links, routing examples and script fixtures offline; run model benchmarks only if requested. Use engineering-lessons for real failures, then propose specific minimal revisions. Changing global behavior requires evidence and owner approval. Do not automatically install external skills or rewrite global policy.

For instruction clarity or style changes, use [instruction editing](references/instruction-editing.md). Read the relevant prose-unslop or humanizer-ru procedure directly when it helps; neither is an independent reviewer or a new owner.

## Before work and at completion
Before substantive work, retrieve up to three matching verified records from an existing relevant, authorized lesson journal. Check scope and versions; skip unrelated journals.

At completion, check the requested result. Report PASS / FINDINGS / ERROR / INCONCLUSIVE / NOT RUN, coverage and limits; a successful command does not prove the whole result. Apply the checkpoint in sibling `engineering-lessons/SKILL.md` yourself. Save only useful evidence-backed observations or compact task outcomes in an existing authorized project journal. Never invent task history, pass off examples as observations, create a journal for trivial work or automatically change global rules.

For package updates use [contracts and graph semantics](references/contracts.md); run `python scripts/lint_skills.py PACKAGE_ROOT` (or installed skills root), inspect findings and warnings. Review permissions and actual tool behavior separately. Maintain one canonical graph with a generated installed mirror; do not load full graph during ordinary tasks.
Use [scoped verification statuses](references/verification-status.md) for new verification tools; add negative fixtures including empty inputs, malformed records and partial coverage.

## Local skill observability (on request or maintenance)
For usage, missed routing or adoption audits, use [local observability](references/observability.md) and `scripts/skill_observability.py collect --skills-root SKILLS_ROOT`. Collect only authorized local logs; do not activate telemetry exporters or expose raw traces. Counts are separate evidence signals, not measured skill effectiveness. A read or invocation is not application; missing events are unknown, not failure. Add a minimal `mark` only for an evidence-backed outcome or routing finding when real session and turn IDs are available. No mandatory task logging, no automatic skill rewrite or removal based on frequency. Use existing engineering-lessons for corrections, not a second knowledge base.

## Public skills repository updates

When updating the public collection identified by tools/check_public.py, SOURCES.md and THIRD_PARTY.md, finish skill edits, run lint and relevant tests, then audit the public tree, diff and outgoing history for secrets, personal metadata, project identifiers and private examples. Use both the checker and manual review. Never copy a private profile or its history wholesale.

After checks pass, record sources and research in SOURCES.md with URLs, revision or date, affected files and whether consulted or adapted. Mark original work when no external sources were used. Update THIRD_PARTY.md, license texts, notices and CHANGELOG.md as applicable. Recheck final staged changes, links, privacy and tests. Commit only reviewed files in the public repository with a public-safe identity. If publication is authorized, rights and privacy are clear and the intended GitHub remote and branch are verified, push normally and verify the remote commit. Otherwise keep the commit local and report blockers. Never force-push, invent a destination or override user restrictions.

For this collection, refresh the evidence in licenses/AUDIT.md when an upstream component changes. Verify its exact revision, applicable file license, attribution, NOTICE, local modifications and bundled assets. Publish only the reviewed public branch, without other refs. Repeat the checks in TODO.md for each release.
