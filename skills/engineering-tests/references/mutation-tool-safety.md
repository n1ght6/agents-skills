# Mutation-testing tool safety

Source: https://github.com/unclebob/mutator (initial review 2026-11-28).
Verify any local installation independently.

`mutator` creates a `.venv` and installs its package on a first launcher run;
its documented operation creates `target/mutation-workers` overlays and writes
`.metrics/mutate/*.edn` snapshots. A baseline executes the user's test command
in the real tree before isolated workers are created. Therefore:

1. Do not run its launcher on first use without explicit installation approval.
2. Inspect test scripts, fixtures, hooks, global paths, network requests and
   credential usage; a worker overlay is not an OS security boundary.
3. Use an isolated disposable project copy, no production credentials, network
   denied if practicable, bounded runtime and `--max-workers 1` initially.
4. Begin with read-only `--scan` where supported. Reuse already reviewed test
   commands. Test script execution is not guaranteed read-only.
5. Exclude giant model training / remote jobs / destructive integration tests.
6. Do not conflate compile failures, uncovered sites and equivalent mutants
   with strong test results. Never delete production code based solely on the
   mutation output. Report limitations and whether analysis was static-only.

The installed crapper parser calls `tree_sitter_language_pack.download()` even
from a scan. Python grammar has been prefetched locally; another language may
still require a separate authorized download. Do not describe a first scan as
network-free merely because it does not execute tests.

On Windows the reviewed mutator timeout handler uses POSIX `os.killpg`.
The small successful local smoke did not exercise timeouts or project-scale
symlink overlays. For runs needing reliable timeout/process-tree isolation,
use an appropriate Linux environment or an independently verified external
process-tree limit; a virtualenv alone does not provide either guarantee.

Alternative: use already-established mutation testing in the project rather
than adding `unclebob/mutator` as an implicit dependency.
