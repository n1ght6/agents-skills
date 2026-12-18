# Impact analysis
1. Identify changed public API, config schema, data invariant and persisted state; find consumers with symbol search, imports and tests. Verify dynamic registrations separately.
2. Compare before/after contract. Prefer compatible transitions and explicit migrations; do not broaden scope to a general rewrite.
3. For high-risk changes verify independent expected behavior and integration boundaries. A green local unit test is insufficient for incompatible consumers.
4. Example: bad = rename a config key and adjust only one caller; good = inventory readers/writers, preserve compatibility if required, test old/new representations and document transition. No generic requirement to maintain legacy behavior when contract permits breaking it.
