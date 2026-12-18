# Architecture Check

For broad refactors inspect import graph, cycles, public boundaries, fan-out and complexity using installed tools; metrics are signals, not instructions to delete. Compare behavior and integration tests. Bad: collapse unrelated modules sharing a helper; good: remove true duplication while preserving independent responsibilities.
