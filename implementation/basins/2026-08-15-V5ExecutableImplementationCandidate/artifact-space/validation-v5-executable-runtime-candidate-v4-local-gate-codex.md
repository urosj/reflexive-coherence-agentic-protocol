# Validation: V5 Executable Runtime Candidate V4 Local Gate

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Author-side R1-R4 closure, regression, provenance, and freeze-readiness gate for executable candidate V4
**Depends on:** `implementation-v5-executable-runtime-candidate-v4-codex.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`, `interpretation-v5-executable-runtime-candidate-v3-five-lens-synthesis-codex.md`

## Purpose

Check that candidate V4 repairs every admitted candidate V3 counterexample
without changing accepted protocol V3, the acceptance oracle, or frozen
predecessors. This author-side gate establishes freeze readiness only and does
not count as independent acceptance.

## VALIDATION

- what was checked:
  - R1 static authority evidence on offer, pending, accepted, refused, direct
    validation, re-entry, CLI, completion, and terminal paths;
  - R2 accepted V3/V4 history through hidden-context, pressure, redirect,
    closure, and generic-completion reopening, with dropped evidence still
    rejected;
  - R3 exact nested contract variants, field disjointness, event vocabulary
    and partition, trace/judgment types and uniqueness, and deterministic CLI
    failure for non-object trace data;
  - R4 complete frozen normative source associations and structural
    function/class/method/diagnostic/contract-branch/test resolution;
  - all 22 frozen requirements, 27 accepted fixtures, complete compatibility
    and authorization complements, strict JSON, result claims, and rejection
    authority;
  - candidate V3 and earlier predecessor immutability.
- how it was checked:
  - acceptance-oracle self-check: 8/8 passing;
  - candidate V4 suite: 70/70 passing;
  - repository implementation regressions: 98/98 passing;
  - direct library and subprocess CLI counterexamples from all five candidate
    V3 reports;
  - coordinated malformed-contract mutations, exact source-anchor comparison,
    Python AST resolution, strict JSON parse, syntax compilation, tree diff,
    and SHA-256 verification.
- observed effect on coherence:
  - all four frozen repair clusters close locally while the event vocabulary,
    open-judgment boundary, and accepted protocol identity remain unchanged.
- observed effect on returnability:
  - authorityless handoff snapshots cannot become last-valid state;
  - legitimate acceptance evidence can take the previously dead-ended exits;
  - malformed development contracts fail deterministically;
  - every repair is re-enterable through a named requirement and test.
- observed fit or mismatch:
  - no author-side mismatch remains; real event truth, authority,
    authentication, routing judgment, persistence, integration, and deployment
    remain intentionally outside the candidate.
- returnability result: `locally-freeze-ready-independent-validation-required`
- validation polarity: positive
- verdict:
  - `accept_for_independent_revalidation_only`

## Consensus notes

- arguments for freezing:
  - the target and blocker admission rules were frozen before candidate V3;
  - all 176 executable checks pass;
  - only the specification, contract, runtime, and tests differ from candidate
    V3, matching the authorized repair boundary;
  - fixtures, live checks, accepted V3, the oracle, and every earlier candidate
    remain unchanged.
- arguments against treating this as acceptance:
  - implementation and this gate share the `codex` identity;
  - no independent lens has reviewed the final candidate V4 hashes;
  - no integration, deployment, protocol derivation, or stable interface was
    tested.
- consensus reached:
  - freeze the exact successor and submit only R1-R4 for independent targeted
    revalidation; do not integrate or promote.
