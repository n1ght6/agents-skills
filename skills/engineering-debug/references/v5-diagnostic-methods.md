# Diagnostic Methods

Use git bisect only with a reproducible test and clean isolated worktree; preserve current changes. Differential debugging compares one controlled input against a known-good version. Profile if evidence points to performance. Bad: random edits until failure disappears; good: identify minimal failing boundary, falsify competing cause, retain regression.
