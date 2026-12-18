---
name: hf-cli
description: "Use the Hugging Face Hub CLI (hf) for Hub models, datasets, papers, repositories, authentication, cache, buckets, Spaces, Jobs and endpoints when the task needs CLI access or troubleshooting. Includes migration from huggingface-cli. Excludes general ML/CV work, local training and storage tasks without a Hugging Face requirement."
---

> Local Codex edition, 2026-12-18. Adaptation or companion guidance for [huggingface/skills](https://github.com/huggingface/skills/tree/25910b3d0ba31a2ba102f901cdc9e008c278a69c). Local changes include routing, scope and verification guidance. Apache-2.0 terms for upstream material.

> Internal procedure, normally selected by the domain owner. Use directly only on explicit user invocation or as a narrow, safe fallback. Keep the authorized scope and permissions; do not start another owner.


# Hugging Face CLI

Use for a task involving Hugging Face resources or the `hf` CLI. A mention of
ML, checkpoints, datasets, papers or cloud storage alone does not make this the
right workflow. Preserve the project's existing training, storage and evaluation
tools unless the user asks to change them. Use an available connected tool when
it already satisfies the request; use this guidance when CLI access is needed.

## Discover the installed interface

Locate `hf` using the current shell's command discovery. Inspect `hf --help`,
then the relevant subcommand's `--help`, and identify the installed version
using the version command that build supports. Do not assume the executable is
installed or that a flag from a newer release exists locally. Prefer `hf` over
the legacy `huggingface-cli` when supported by the selected environment.

If the CLI is missing or a feature is unsupported, use an adequate existing tool
or report the precise gap. Install or update only when needed within the user's
authorized task, using the target OS and the incumbent environment/package
manager. Do not run a Bash installer on Windows by default or upgrade a working
environment solely to match this skill's examples. Consult current official
documentation when an installation or migration needs version-specific details.

## Perform the requested operation

Resolve the exact repository/resource, type, revision, paths and account from
the request and available context. Check authentication with an identity/status
command when needed; never print a token or dump the environment. Reuse existing
credentials without embedding secrets in commands or reports.

For unfamiliar command families, read only the relevant section of the
[command snapshot](references/commands.md). It was generated with
`huggingface_hub v2.4.0` and is a lookup aid, not proof of local support or an
instruction to install, update, publish or delete anything. Installed help and
current official documentation take precedence over that snapshot.

Keep transfers, paid compute, sharing and deletions within the requested scope.
Use supported previews for consequential operations when useful, then verify
the actual result from command status and the resulting resource or local files.
Report identifiers/revisions and any incomplete step without claiming success
from a command listing alone.

This is a local adaptation of the generated hf-cli skill. Regeneration can
replace local changes, so
do not run `hf skills add --force` or skill updates merely to refresh examples.

For relevant nontrivial work only, see [targeted method](references/v5-ml-routing.md).
