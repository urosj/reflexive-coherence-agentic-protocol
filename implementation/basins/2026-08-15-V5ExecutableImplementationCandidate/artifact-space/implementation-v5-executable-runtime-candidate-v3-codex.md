# Implementation: V5 Executable Runtime Candidate V3

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Acceptance-gated third executable candidate for the bounded V5 record and transition kernel
**Depends on:** `artifact:artifact-v5-executable-runtime-candidate-v3-acceptance-contract`, `implementation:implementation-v5-executable-runtime-successor-v2-codex`, `interpretation:interpretation-v5-executable-runtime-successor-v2-targeted-synthesis-codex`

## Purpose

Record the implementation of the frozen pre-candidate acceptance oracle without
mutating either earlier executable candidate or the accepted V3 protocol
source.

## IMPLEMENTATION

- move:
  - copied frozen `candidate-v2/` into separately recoverable `candidate-v3/`;
  - changed only the executable specification, JSON contract, runtime, and
    tests; fixtures and live-check records remain byte-identical;
  - bound the machine contract to acceptance JSON SHA-256
    `35619c79680973560066c73e801c2b497eaf8bcb2d24a766e867dfe0c8990f74`;
  - replaced the partial protected-state matrix with the complete nine-class
    source-state/event matrix;
  - added candidate-side pending handoff/escalation ingress checks;
  - added protected waiting-owner and handoff phase-evidence validation;
  - required changed authority-disposition text after receiver acceptance;
  - rejected every byte-identical non-terminal candidate;
  - separated reviewed verification from digest equality in development mode;
  - validated the complete nested contract shape;
  - expanded the trace to exactly one entry for each of 22 frozen acceptance
    requirements, with resolvable sources, runtime rules, positive tests, and
    negative tests;
  - expanded the suite from 50 to 66 tests.
- source reconciliation:
  - implemented protected pending-state ingress, not the rejected stronger rule
    that only `handoff_offered` may first name an intended receiver;
  - a `handoff_ready` record may name `handoff_offered_to` before the offer is
    consumed, matching accepted V3's boundary example;
  - no event truth, receiver authentication, semantic routing, persistence,
    deployment, integration, or execution behavior was added.
- reasoning:
  - the previous repair checked authorization from the source state but did not
    constrain every candidate lifecycle phase; the frozen oracle closes both
    sides of the transition before this implementation is judged;
  - requirement ids and reviewer admission rules make later findings
    classifiable as a candidate violation, closure-oracle defect, V3
    contradiction, regression, or non-blocking follow-on.
- expected effect on coherence:
  - weaker events can no longer manufacture stronger pending or accepted
    lifecycle stages;
  - result claims, state advancement, phase evidence, and contract provenance
    have one mechanically testable meaning.
- expected effect on returnability:
  - all predecessor files stay recoverable;
  - the acceptance JSON, candidate specification, contract, runtime, and tests
    form a fixed re-entry chain;
  - future review must cite the violated frozen requirement rather than widening
    scope implicitly.

## Local gate evidence

- acceptance-oracle self-check: 8/8 passing;
- candidate V3 suite: 66/66 passing;
- repository implementation regressions: 98/98 passing;
- accepted V3 fixtures: 27/27 conform;
- canonical contract digest:
  `21897c29d443563e8d0f61212640800e942b41a36c4dbf031b052440000ed9e0`;
- strict JSON parse and Python syntax: passing;
- candidate V2 hashes: unchanged;
- candidate V3 `__pycache__`: absent before freeze.

## Validation state

- positive validation links:
  - local gate to be recorded separately;
- contradictory validation links:
  - none at implementation time;
- current acceptance state: author-side implementation complete; exact freeze
  and independent five-lens revalidation required before acceptance.
