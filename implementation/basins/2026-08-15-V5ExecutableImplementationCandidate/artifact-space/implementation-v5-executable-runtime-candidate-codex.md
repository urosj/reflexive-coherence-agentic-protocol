# Implementation: V5 Executable Runtime Candidate

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Basin-local candidate under `candidate/implementation/`
**Depends on:** `proposal:proposal-v5-executable-runtime-contract-codex`

## Purpose

Record the first executable translation of the accepted V5 V3 closed contract,
including its machine-readable source lock, validation behavior, transition
guard, fixtures, tests, and live-check inputs.

## IMPLEMENTATION

### Candidate inventory

```text
candidate/
├── implementation/
│   ├── specifications/v5-executable-runtime.md
│   └── src/
│       ├── v5_contract.json
│       ├── v5_runtime.py
│       └── tests/
│           ├── fixtures/v5_records.json
│           └── test_v5_runtime.py
└── live-check/
    ├── pre-question.json
    └── post-question.json
```

### Implemented behavior

`v5_contract.json` carries the exact seven V3 source hashes and mirrors the
accepted fingerprint's:

- six global fields;
- 33 triggered fields;
- ten routes, seven actions, four owners, and five foreground axes;
- route/action and action/owner compatibility maps.

`v5_runtime.py` provides:

- `validate_record`, with missing, type, empty, unknown, enum, and pair
  diagnostics;
- `transition`, with action-event authorization and event postconditions;
- question, continuation, handoff, escalation, preservation, reopening, and
  execution-exit mechanics;
- precedence interrupts for closure, redirect, hidden context, and pressure;
- functional rejection that leaves the last valid record authoritative and
  returns raw rejected input;
- a JSON CLI that performs no state-file writes.

The runtime never trims, stringifies, defaults, repairs, or mutates input.

### Mechanically enforced boundary

The implementation accepts a runner-proposed event and candidate record. It
does not infer the event or choose the route. This keeps the following open:

- whether pressure or hidden context is present;
- whether direction is sufficient or work is shaped;
- which route best fits language and circumstances;
- whether evidence, authority, receiver acceptance, or a preserved-state
  change is substantively adequate.

### Candidate repairs during implementation

The first test run exposed an unhashable wrong-type enum value reaching a set
membership check. The validator was repaired to gate enum compatibility on
declared string values, preserving the required wrong-type diagnostic instead
of raising.

A subsequent manual contract pass added two bounded checks already required by
V3:

- a consumed continuation or human-response release cannot advance to an
  identical record;
- `handoff_offered` must carry `handoff_offered_to`.

No accepted V3 source file was changed.

### Current evidence

- 27 accepted example records represented as conforming JSON fixtures;
- all declared route/action and action/owner pairs exercised;
- all 33 triggered fields tested with strings and five wrong JSON value types;
- all declared event families exercised;
- V3 hash and fingerprint alignment checked;
- standard-library CLI exercised through subprocess;
- one live valid question transition and one rejected repeat inspected.

These are candidate-local conformance results. They do not establish
independent acceptance, route quality, live usability, safety, or promotion
readiness.

### Returnability and later targets

Read `candidate/implementation/specifications/v5-executable-runtime.md` first.
It documents operations, event postconditions, diagnostics, test coverage,
judgment boundaries, and possible later paths under `implementation/`.

All files remain in this basin. Stable promotion and `protocols/v5` derivation
remain separate decisions.

## Validation state

- positive validation links: `validation-v5-executable-runtime-local-gate-codex.md`
- contradictory validation links:
- current acceptance state: open
