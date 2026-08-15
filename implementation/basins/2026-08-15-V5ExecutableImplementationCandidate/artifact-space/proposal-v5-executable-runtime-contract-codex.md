# Proposal: V5 Executable Runtime Contract

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** First executable V5 record-validation and transition-enforcement candidate
**Depends on:** accepted V3 specification in `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/specification-candidate-v3/protocols/v5/`; predecessor commit `39927d6`

## Purpose

Define the smallest honest executable slice of V5: closed record conformance,
declared compatibility, bounded action consumption, named release events, and
last-valid-state preservation. Keep open route and pressure judgments visible
as runner responsibilities.

## PROPOSAL

### Proposed continuation

Create a basin-local candidate mirroring later stable targets:

```text
candidate/implementation/
├── specifications/v5-executable-runtime.md
└── src/
    ├── v5_contract.json
    ├── v5_runtime.py
    └── tests/
        ├── fixtures/v5_records.json
        └── test_v5_runtime.py
```

The Python runtime will provide:

- deterministic record diagnostics;
- exact closed-enum and compatibility checks;
- a transition operation that consumes the last authorized action;
- priority interrupts for closure, redirect, hidden context, and pressure;
- named `preserve_only` release events;
- terminal `enter_execution` behavior;
- rejection results that return the unchanged last valid record together with
  raw rejected input;
- a read-only JSON CLI for record and transition checks.

### Why this slice

V3 explicitly authorizes executable assistance for closed values and declared
transitions while reserving open predicates for judgment. A natural-language
router would cross that boundary. A validator alone would leave action
consumption and no-downgrade behavior untested. This slice covers the full
mechanically decidable contract without presenting itself as an autonomous V5
runner.

### Acceptance criteria

Positive invariants:

- every declared route/action and action/owner pair is accepted;
- all accepted V3 example records are conforming;
- `ask_one`, `handoff_only`, `escalate`, `continue_light`, and
  `enter_execution` receive their declared postconditions;
- named releases can leave `preserve_only` only under compatible conditions.

Negative invariants:

- missing, empty, wrong-type, unknown, invalid-enum, and incompatible values
  are rejected without coercion;
- an invalid candidate never replaces the last valid record;
- an unanswered question cannot authorize another question;
- closed state, pending escalation, pending handoff, and consumed execution
  cannot silently downgrade to light continuation.

Live produced-state check:

- run the CLI through one valid question transition and one invalid attempted
  repeat, then inspect that the latter returns the previous waiting record as
  authoritative.

### Non-goals

- automatic natural-language route selection;
- deciding whether pressure, evidence, or enough direction is present;
- running V3 or V4 after `enter_execution`;
- a network API, UI, or persistent service;
- editing `implementation/src/`, `implementation/specifications/`,
  `protocols/v5/`, or repository-facing guidance;
- claims of generalized usability, safety, or implementation acceptance.

### Returnability

Re-entry begins with the candidate implementation specification, then the
machine-readable contract, runtime module, tests, and recorded validation.
Every rule implemented in code must point back to a named V3 source section.

## Validation state

- implementation links: `implementation-v5-executable-runtime-candidate-codex.md`
- positive validation links:
- contradictory validation links:
- current acceptance state: open
