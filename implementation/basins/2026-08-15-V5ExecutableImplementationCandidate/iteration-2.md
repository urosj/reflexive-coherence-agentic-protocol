# Iteration 2: First executable candidate

## Target gap

Closed V5 fields, compatibility, action consumption, and release rules existed
only as prose and JSON metadata.

## Scope boundary

No open judgment predicate, stable implementation path, or public protocol
surface is automated or changed.

## Concrete deliverable

The candidate now contains a source-locked contract, Python validator and
transition guard, 27 accepted-record fixtures, conformance tests, implementation
specification, and two live-check inputs.

## Operational hypothesis and failure condition

The implementation should make invalid mechanical state visible without
pretending to decide route meaning. It fails if bad values raise instead of
diagnosing, rejected input advances authority, or an event bypasses action
consumption or release rules.

## Validation plan

- unit and fixture suite;
- source hash and contract alignment;
- Python compilation;
- one valid produced transition;
- one invalid repeat showing unchanged authority;
- full basin structural validation.

## Re-entry and write-back

Read the implementation specification, runtime contract, implementation
artifact, and tests. Output remains basin-local and awaits independent
validation.

## Outputs

- `artifact-space/implementation-v5-executable-runtime-candidate-codex.md`
- `candidate/implementation/specifications/v5-executable-runtime.md`
- `candidate/implementation/src/v5_contract.json`
- `candidate/implementation/src/v5_runtime.py`
- `candidate/implementation/src/tests/fixtures/v5_records.json`
- `candidate/implementation/src/tests/test_v5_runtime.py`
- `candidate/live-check/pre-question.json`
- `candidate/live-check/post-question.json`
