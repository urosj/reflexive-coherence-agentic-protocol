# Validation: V5 Executable Runtime Candidate V3 Local Gate

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Author-side closure, regression, provenance, and freeze-readiness gate for candidate V3
**Depends on:** `implementation-v5-executable-runtime-candidate-v3-codex.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`

## Purpose

Check that candidate V3 implements the exact pre-frozen acceptance contract,
preserves its predecessors, passes the complete local oracle, and is safe to
freeze for independent review. This is an author-side gate and therefore does
not count as independent acceptance.

## VALIDATION

- what was checked:
  - acceptance contract identity and its 22 closed requirement ids;
  - all seven accepted V3 source hashes;
  - complete nine-class source-state/event authorization;
  - candidate-side handoff and escalation lifecycle ingress;
  - protected owner, receiver, phase-evidence, and source-authority continuity;
  - exact-repeat and universal non-idempotent state advancement;
  - reviewed, canonical-development, and altered-development identity claims;
  - complete contract-shape mutation rejection;
  - source-anchor, runtime-rule, and positive/negative-test trace resolution;
  - strict JSON, live CLI behavior, fixture parity, regression safety, and
    predecessor hash preservation.
- how it was checked:
  - `test_acceptance_contract.py`: 8/8 passing;
  - candidate V3 `test_v5_runtime.py`: 66/66 passing;
  - repository `implementation/src/tests`: 98/98 passing;
  - 27/27 accepted V3 fixture records conform;
  - direct exhaustive source-state/event and candidate-ingress matrices;
  - nested contract mutation matrix;
  - direct and CLI contract identity checks;
  - strict JSON parse, Python syntax compilation, tree comparison, and SHA-256
    verification.
- observed effect on coherence:
  - every known V2 residual maps to and passes a frozen requirement;
  - source authorization and candidate lifecycle validity are now separate,
    explicit checks;
  - the implementation preserves the accepted V3 allowance for naming a
    receiver before an offer becomes protected pending state.
- observed effect on returnability:
  - both earlier candidates and the acceptance oracle remain independently
    recoverable;
  - every candidate rejection keeps the raw candidate and prior authority;
  - every future review blocker must cite a frozen requirement, regression, or
    exact oracle contradiction.
- observed fit or mismatch:
  - no local mismatch was found; open semantic judgment and real event truth
    remain explicitly outside the implementation.
- returnability result: `locally-freeze-ready-independent-validation-required`
- validation polarity: positive
- verdict:
  - `accept_for_independent_revalidation_only`

## Consensus notes

- arguments for proceeding to independent review:
  - the acceptance oracle was frozen before candidate V3 existed;
  - all 172 executed checks pass: 8 acceptance, 66 candidate, and 98
    repository regression tests;
  - the canonical contract digest equals the runtime's reviewed identity;
  - only four files differ from frozen candidate V2, exactly matching the
    intended specification/contract/runtime/test boundary;
  - neither V2 nor accepted V3 drifted.
- arguments against treating this as acceptance:
  - implementation and local gate share the `codex` identity;
  - no independent role lens has reviewed the exact candidate V3 hashes;
  - no integration, persistence, downstream API, deployment, or protocol
    derivation was tested.
- consensus reached:
  - freeze the exact candidate V3 files and run the same five independent
    lenses under the frozen admission rule; do not integrate or promote.
