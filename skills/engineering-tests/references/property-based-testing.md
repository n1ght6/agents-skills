# Property-based testing

Start from the public contract, applicable project rules and existing test tools.
Choose a property that could fail for a realistic defect; generation alone does
not make an assertion meaningful. Use this reference for authoring, reviewing or
interpreting property tests, without changing a read-only review into test writing.

## Choose the relation

| Contract shape | Useful check | Important qualification |
|---|---|---|
| Lossless serialization or coordinate conversion | Convert and reverse, then compare | Compare semantic values; define precision and canonical representation |
| Canonicalization | A second application leaves the result unchanged | Also check validity and preservation of meaning; a constant result is idempotent too |
| Geometry or augmentation | A permitted transformation preserves the specified relation | Derive invariants from the operation; cropping need not preserve area |
| Optimized implementation | Compare with an independent reference | Shared helpers can reproduce the same bug in both paths |
| Collection transformation | Check ordering, membership and multiplicity together | Sorted output alone permits dropping every element |
| Stateful API | Generate action sequences and compare with a simple model | Include preconditions, rejected actions and observable side effects |

Commutativity, associativity and identity laws apply only when the contract
actually guarantees them. Floating-point arithmetic is not generally associative.
Do not reproduce implementation arithmetic as the expected result or count
repeated calls as a determinism check unless hidden state is a realistic concern.

## Generate inputs that exercise the contract

- Encode bounds and relationships in the strategy. Generate a valid shape first
  and derive dependent fields, rather than rejecting almost every random tuple.
  Keep invalid-input tests separate, with the documented rejection behavior.
- Reuse Hypothesis, fast-check or the incumbent library. In Hypothesis, use
  composite strategies or dependent draws for related dimensions. Reserve
  `assume()` and filters for constraints that are difficult to generate directly;
  inspect rejected cases and health checks rather than suppressing them globally.
- Add explicit examples for known boundaries and historical failures. Cover
  empty and singleton inputs, duplicates, boundary values and malformed values
  where the interface permits or rejects them. Include NaN/infinity only when
  they belong to the input contract or its rejection tests.
- Keep generated cases independent: reset mutable state, isolate files and mock
  external nondeterminism. Do not use production systems as fuzzing targets.

For numerical and OBB work, construct valid rectangles or polygons according to
the actual API. Unrestricted point permutations can create self-intersections.
Account for equivalent corner orders, angle periods and width/height conventions
when comparing representations. Test thin shapes, image edges and small positive
overlaps explicitly. Choose absolute/relative tolerances from scale, units and
the algorithm's precision; do not loosen them simply to hide a counterexample.
Apply repository-specific geometry and matching rules rather than inventing a
new minimum area, overlap threshold or label policy inside a test.

## Keep failures reproducible and informative

Use existing local/CI profiles and choose an input budget proportional to runtime.
Adjust a deadline only when it measures machine speed rather than the contract;
do not disable health checks to conceal filtering or state leakage. Preserve
available seeds, replay blobs, library versions and minimized failing inputs.
Retain a useful counterexample as an explicit regression case when appropriate.

On failure, reproduce the minimized case and check three possibilities: a real
implementation defect, a false property, or a generator violating preconditions.
Catch only documented exceptions for invalid input. Do not turn unexpected
exceptions into successful cases or change the contract to make the test pass.

If no property-testing library is installed, first identify the specific benefit.
Add a small test dependency only when within the authorized scope and project
policy. Otherwise use bounded, deterministic cases where useful and state that
they do not provide shrinking or property-library exploration; do not silently
install a framework or stop an otherwise authorized task for a routine choice.

## Review checklist

Can an incorrect implementation satisfy the assertion trivially? Does the
generator exercise the claimed domain, including meaningful boundaries? Does
the expected result have independent support? Is the failure reproducible? When
useful, try a representative faulty implementation in an isolated copy to show
that the property detects it. A finite successful run is evidence for the sampled
domain, not a proof over all inputs.

## Sources and adaptation

Adapted on 2026-11-27 from Trail of Bits
[property-based-testing](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/property-based-testing/skills/property-based-testing/SKILL.md)
and [generation guidance](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/property-based-testing/skills/property-based-testing/references/generating.md).
Upstream and this adapted reference are licensed under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The material is provided without warranties; no upstream endorsement is implied.
Local changes: integrated the method into engineering-tests, added numerical and
geometry qualifications, counterexample triage and project-scoped dependency
handling; omitted upstream tool metadata and mandatory approval steps.

Links pinned on 2026-12-17 to the reviewed revision. Original import revision unknown.
