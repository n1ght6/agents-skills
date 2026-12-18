# Dryer setup for an explicitly requested heavy/total refactor

Applies only to heavy mode with separate explicit installation approval. Heavy refactor alone does not grant permission.

**Preflight**:

1. Confirm this exact user request includes e.g. «жёсткий рефакторинг»,
   «тотальный рефакторинг», «рефакторинг проекта/модуля» (not a normal build).
2. Find existing Docker/venv/project installations via known tool paths and
   `scripts/tool_registry.py status`. Do **not** execute untrusted binaries.
3. Check network, third-party execution, sandbox, licence and local project
   policies. If disallowed, do not install. State why and use manual inspection.
4. Inspect pinned upstream source at `https://github.com/unclebob/dryer` for
   packaging scripts and dependencies before any install. Pin a full 40-char
   commit SHA (not `main`/`master`/floating branch), verify checkout HEAD.
5. Install into a dedicated **user-owned local path** separate from the project
   (e.g. `~/.local/share/agent-skill-tools/dryer/<commit>/`) or the user's
   chosen tools directory. Avoid global `pip`, `sudo`, shell pipes and existing
   environment mutation. The upstream `./dryer` launcher creates `.venv` on
   first run; ensure source/install steps have been approved before execution.
6. Verify `git rev-parse HEAD`, package identity, executable entrypoint and
   `--help` inside a scratch directory without access to real project secrets.
   Check whether help creates files. Do not claim verification unless executed.
7. Register the exact checkout path, command path, full revision and verification
   state using `python scripts/tool_registry.py register-dryer --path
   <absolute_checkout> --revision <40_char_sha> --entrypoint <absolute_entrypoint>`.
   The registry is **inside this skill** at `references/tool-locations.local.json`.
   If the installed skill directory is read-only, report the path and lack of
   persistence and request a writable install/config path. Do not silently edit
   unrelated global files.
8. For updates, repeat source review and re-register a new immutable revision.
   Never silently upgrade on each invocation.

**Usage:** Run from an approved disposable project copy, with explicit narrow
paths; Dryer can overwrite `<cwd>/.metrics/dry.edn`. Verify the `dry.edn`
output and changed files before/after. Candidate similarity alone does not
justify merging functions.

### Automated helper

The registry script can safely **record and verify** a manually prepared
installation; it does not perform network downloads or execute tools. This
separates the security-sensitive install from the metadata update. The agent
should perform the approved pinned installation using the host's normal
package-management tools in heavy mode, then register its exact location.
