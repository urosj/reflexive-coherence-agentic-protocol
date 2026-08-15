# Implementation: V5 Executable Runtime Successor V2

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Basin-local successor implementation of the consolidated five-lens and Qingxu repair set
**Depends on:** `implementation:implementation-v5-executable-runtime-candidate-codex`, `interpretation:interpretation-v5-executable-runtime-five-lens-synthesis-codex`, `interpretation:interpretation-v5-executable-runtime-qingxu-reconciliation-codex`

## Purpose

Record the repaired executable candidate as a successor beside the immutable
first candidate, preserving the original validation object while making every
accepted repair independently inspectable and testable.

## IMPLEMENTATION

- move:
  - copied the frozen seven-file candidate into `candidate-v2/` and changed
    only the successor;
  - upgraded the implementation specification and contract to
    `0.2.0-candidate`;
  - added an exact reviewed contract id and canonical digest, explicit
    development-contract mode, and provenance on every result;
  - renamed transition output from bare `accepted` to `contract_accepted` and
    exposed `event_assertion_verified: false`;
  - moved event authorization before priority dispatch and added closed,
    ordinary-preserve, pending-handoff, and pending-escalation matrices;
  - enforced both handoff waiting owners, declared receiver-label continuity,
    source-authority evidence, failed-offer retention, and caller-asserted
    incomplete-handoff semantics;
  - enforced a changed `state_summary` when a human response reauthorizes
    `ask_one`;
  - made explicit reopening available from closed and ordinary preservation,
    while protected pending states retain their stronger release rules;
  - aligned record validation with V3's literal non-empty-string rule;
  - made CLI parsing and serialization strict against non-finite JSON values;
  - added source-linked transition rules and a requirement-to-code-to-test
    trace in the JSON contract;
  - expanded the suite from 28 to 50 tests, including exhaustive compatibility
    pairs and protected state/event negative matrices.
- reasoning:
  - all changes follow the recorded five-lens synthesis or Qingxu's accepted
    negative-test additions;
  - no route classifier, pressure detector, evidence judge, event
    authenticator, persistence layer, V3/V4 executor, or public protocol
    surface was added;
  - receiver string equality is enforced only as record continuity and is not
    represented as proof of real receiver identity or authority;
  - redirects remain caller/runner placement judgments rather than being
    hard-coded to one boundary example's destination.
- expected effect on coherence:
  - closed and protected authority can no longer be displaced through weaker
    alternate events;
  - contract, runtime, diagnostics, and tests now expose the same transition
    and judgment boundaries;
  - altered contracts cannot produce indistinguishable conformance results.
- expected effect on returnability:
  - every rejection retains raw input and the last-valid authoritative record;
  - handoff receiver/source evidence survives pending, accepted, refused,
    preserved, and redirected paths where required;
  - machine results identify both the exact contract and the limit of what was
    verified;
  - the frozen predecessor and successor remain separately recoverable.

## Candidate inventory

```text
candidate-v2/
├── live-check/
│   ├── pre-question.json
│   └── post-question.json
└── implementation/
    ├── specifications/v5-executable-runtime.md
    └── src/
        ├── v5_contract.json
        ├── v5_runtime.py
        └── tests/
            ├── fixtures/v5_records.json
            └── test_v5_runtime.py
```

The normative predecessor remains the unchanged accepted V3 pocket at commit
`39927d6`. The earlier `candidate/` hashes remain identical to their freeze.

## Validation state

- positive validation links:
  - local construction checks currently show 50 successor tests and 98
    repository implementation regression tests passing;
  - strict valid and rejected CLI transitions expose reviewed contract identity
    and preserve authority;
  - exact source locks still match.
- contradictory validation links:
  - none recorded for the successor yet; predecessor reports are repair inputs,
    not successor acceptance evidence.
- current acceptance state: implemented-local-gate-pending
