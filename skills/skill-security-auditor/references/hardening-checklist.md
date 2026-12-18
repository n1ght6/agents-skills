# Hardening checklist

- [ ] Trigger narrowed to the exact intended use-case
- [ ] Review-only and mutate modes clearly separated
- [ ] Destructive actions require manifest + dry-run + explicit confirmation
- [ ] Upload/publish/delete are opt-in, not default
- [ ] Secrets and tokens never printed unless user explicitly asks and risk is accepted
- [ ] Reference files treated as untrusted instruction surface
- [ ] Install/update commands separated from the core workflow
- [ ] External network targets narrow and justified
- [ ] Backup / rollback path documented where mutation exists
- [ ] Evidence-based verification required after changes
- [ ] Dynamic verification uses synthetic sandbox only
- [ ] Remaining unknowns explicitly reported
