# Local skill observability (v6.1)

Use on request or during an authorized maintenance review, not on every task. One owner runs the collector; no daemon, external analytics, model calls, new dependencies or configuration changes. The collector reads existing Codex `sessions/` and `archived_sessions/` below CODEX_HOME, optionally a user-provided flat local telemetry JSONL export. `--codex-home` overrides discovery; `--skills-root` is the actual installed collection or extracted package root. Use `--output-dir` to isolate test runs. Check actual logs and version before interpreting coverage. The logs themselves may be sensitive; do not send them to a model or outside the device. `zstandard` is optional if already present for `.jsonl.zst`; otherwise these files are counted as unsupported. No external exporter is enabled.

```bash
python skill-maintenance/scripts/skill_observability.py collect --skills-root .
# from the installed skills root, or supply its absolute path
python skill-maintenance/scripts/skill_observability.py collect --skills-root . --telemetry-jsonl /local/events.jsonl
```

Output under `${CODEX_HOME:-~/.codex}/skill-analytics/`: `usage.jsonl`, `summary.json`, `summary.md`, local random `key`, optional `manual.jsonl`. These are snapshots rebuilt from available input; retain a protected local copy if historical snapshots are needed before source log cleanup. Key is needed to join hashed IDs over time; do not share it. No user/assistant messages, code, stdout, command strings, raw IDs or paths are written. Metadata (skill name, known model/version, timestamp, effort, evidence category) is retained; inspect even minimized data before sharing. Local permissions depend on OS; verify access controls, especially on Windows. Do not copy arbitrary secrets into metadata fields. Output directory lock prevents cooperating concurrent writers; if interrupted, inspect PID and remove a stale lock only after confirming process exit. Files are replaced atomically individually; after interruption rerun collect to regenerate the complete snapshot.

## Evidence levels
- `discovered`: structured discovery event in supplied telemetry, not evidence of use.
- `invoked_explicit`, `invoked_implicit`: structured native invocation only, not necessarily execution.
- `skill_read_attempt`, `resource_attempt`: recognizable structured tool call. Do not infer use from mentions in prompts, prose or tool output.
- `skill_file_read`, `resource_executed`: recognizable call paired with successful harness exit status. A completed command may still have read only part of a file or performed no useful work. Nonzero/unknown exits remain attempts (including a legitimate verifier reporting findings). Direct read APIs without exit metadata remain attempts. The parser intentionally skips compound shell syntax, dynamic paths, arbitrary inline code, unsupported commands and ambiguous records. Matching historical `.agents/skills` and `.codex/skills` roots by name does not prove they were the same package/version.
- `applied_confirmed`, `success_confirmed`, `missed_confirmed`, `false_positive_confirmed`: explicit user/owner evidence-backed marks; not automatically proven by the tool. A success mark is independent of a prior applied mark; do not sum them. No fabricated confirmations; a verified task outcome does not prove causal contribution by a skill.

Example manual checkpoint (placeholders, use actual IDs and evidence):

```bash
python skill-maintenance/scripts/skill_observability.py mark --skills-root . --skill cv-engineering --kind applied_confirmed --session ACTUAL_SESSION_ID --turn ACTUAL_TURN_ID --evidence test
```

Evidence categories: artifact, test, user_confirmation, review, trace_review. Actual evidence remains in authorized project records/engineering-lessons. No free-text note in analytics. Model, effort, skill version may be given only if known; never attribute current versions retrospectively. Manual marks are deduplicated by session, turn, skill and kind. Correct an invalid manual mark by backing up the ledger and reviewing the exact event ID; no automatic deletion.

## Interpretation and limitations
Distinct event categories, sources and observed session-turn pairs are reported independently. `unique_tasks` is a proxy for distinct identified session-turn pairs, not semantic tasks; child turns are separate, parent IDs are hashed when known, unknown parent is not proof of main-agent execution. Repeated reads in distinct calls remain distinct; duplicates with known identity collapse. Native telemetry and rollout may describe the same activity, so do not sum as a single invocation count. Unknown IDs, historical versions, task class, routing owner or model remain unknown; no guessing. Flat local telemetry schema accepts event_name/name/event.name, known skill name, explicit/implicit invocation type and optional session/turn fields; OTLP envelopes, metric-only counters, and other versions may be unhandled. The supported patterns are tested with synthetic fixtures, not a live installed Codex. Coverage reports missing roots, parse failures, skipped compression and unhandled records; zero is not proof of non-use. Never estimate false-positive or recall rates from unlabelled tasks. No causal inference or model comparison without comparable, adequately labelled tasks. Do not automatically delete rare skills or rewrite triggers. Compare actual case classes, observed misses, verified outcomes, cost if independently known, and negative transfer; use the existing lesson pipeline for evidence-backed changes.

Research basis: AgentTrace, Parsing the Stream, TraceTrial-Bench, SkillBuffBench, AgentSkillOS, SkillRouter and model-aware delegation, see [research.md](research.md). Official source references: https://github.com/openai/codex/blob/main/codex-rs/otel/README.md and https://github.com/openai/codex/blob/main/codex-rs/rollout/src/recorder.rs . Review installed version and actual schema before relying on counts.

Supply each project catalog with repeatable --project-skills-root LABEL=PATH. Project keys are LABEL/skill-name; global keys remain unchanged. Exact roots take precedence, repeated roots are scanned once, and unresolved historical project paths remain unknown. The same session scan feeds all scopes.

On Codex 0.174.0-alpha.17, a tool call can be a custom_tool_call with literal JavaScript and a custom_tool_call_output containing input_text blocks. Only the supported single exec wrapper is parsed. The result must carry a structured exit code. Compound commands, computed JavaScript and yielded results remain unknown. Reads do not establish activation or application.

Run the anonymized rollout regression with python -B tests/test_observed_rollout.py. The project lesson reader also supports read-only validate and search on explicit engineering-lesson Markdown blocks in an existing document.

See [local hook collection](observability-hooks.md) for the opt-in Bash hook and its coverage, privacy and duplicate handling.
