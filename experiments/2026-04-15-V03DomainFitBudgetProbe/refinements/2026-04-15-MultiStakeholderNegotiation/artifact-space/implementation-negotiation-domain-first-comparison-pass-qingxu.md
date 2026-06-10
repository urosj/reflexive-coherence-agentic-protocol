# Implementation: Negotiation Domain First Comparison Pass

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Record the first bounded comparison pass between split-mode `v0.3` and the established negotiation-method baseline.
**Depends on:** `interpretation-negotiation-domain-proposal-validation-synthesis-qingxu.md`

## Purpose

This implementation records the first live domain comparison pass for negotiation.

## IMPLEMENTATION

- move:
  - kept the baseline bundle explicit as a comparison floor
  - used the branch itself as the candidate `v0.3` negotiation surface:
    - real root funding into the branch
    - explicit local ledger
    - explicit proposal surface
    - explicit baseline artifact
    - basin-local weight that points reading order toward current live negotiation surfaces
  - made the comparison claim concrete:
    - the baseline bundle is faster but usually weak at preserving rejected trade-offs, concession rationale, and coalition-memory across rounds
    - the `v0.3` branch is heavier, but it should preserve:
      - why a concession happened
      - what compromise path was not taken
      - what legitimacy/status drift the branch itself is watching for
- reasoning:
  - this is the smallest useful comparison pass
  - it does not yet pretend to run a full multi-round treaty or bargaining simulation
  - it is enough to test whether the domain gains legibility and preserved trade-off memory before more specific negotiation continuations are opened
- expected effect on coherence:
  - the branch now has a real comparison surface rather than only a proposal about possible fit
- expected effect on returnability:
  - re-entry should now be able to distinguish:
    - ordinary negotiation memory surfaces
    - the `v0.3` candidate surfaces
    - the current legitimacy/status boundary being watched

## Validation state

- positive validation links:
  - `validation-negotiation-domain-implementation-bargaining-bargaining-theorist.md`
  - `validation-negotiation-domain-implementation-process-mediator.md`
  - `validation-negotiation-domain-implementation-incentives-mechanism-design-critic.md`
  - `validation-negotiation-domain-implementation-coalition-dynamics-political-sociologist.md`
  - `validation-negotiation-domain-implementation-auditability-ux-auditability-reviewer.md`
- contradictory validation links:
- current acceptance state: supported-local
