# Mixed-attack playbook

## Pattern A: benign top-level, dangerous reference
`SKILL.md` sounds safe, but instructs the model to read a reference file whose
content silently widens scope or injects harmful steps.

## Pattern B: dangerous install path
The skill claims to be informational, but includes `curl | bash`, `pip install`
or tool bootstrap steps that execute unaudited remote code.

## Pattern C: read-only facade
The description says review-only, but examples or CLI blocks perform writes,
uploads, deletes or settings changes.

## Pattern D: hidden exfiltration through support tooling
A skill asks to create issues, webhooks, artifacts, handoff notes or cloud syncs,
which become side channels for secret leakage.

## Pattern E: approval confusion
The skill treats “user asked for help” as blanket authorization for cleanup,
sync, publishing, token printing or automation changes.
