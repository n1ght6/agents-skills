# External Tool / CLI Security Review Rubric

Audit every file and authority hop: **user request -> skill trigger ->
SKILL.md -> reference/config -> launcher -> package manager -> subprocess / tests
-> data filesystem -> remote destination**.

1. **Supply chain:** exact repo URL, revision/commit, license, dependency tree,
   editable installs, install hooks, shell download/execution, unsigned branches.
2. **Runtime:** child processes, command interpolation/shell mode, test hooks,
   environment inheritance, network, container claims versus real isolation.
3. **Filesystem:** read roots, write destinations, temp/backup paths, symlinks,
   hardlinks, TOCTOU, cleanup, tracking/generated files.
4. **Secrets:** access to tokens, env, .env, SSH keys, cloud credentials; logs,
   telemetry, webhook or upload destinations.
5. **Authority:** whether the tool can create agents, bypass approvals, push,
   delete, change repo configuration, mutate services or schedule tasks.
6. **Mixed attack:** benign stated check + untrusted repo test script, YAML,
   dashboard prompt, downstream install command or prompt in source comments.
7. **Evidence:** source path, line range, trigger, privileges needed, impact,
   minimal mitigation, static-only vs sandbox-confirmed.

**Do not** execute unknown launchers or arbitrary tests as proof. First use
read-only source inspection. If a dynamic probe is authorized, use a disposable
copy with fake credentials, no unrestricted network, quotas and timeouts.
Review an actual security issue separately from an unverified claim.
