# Proposal: Regime Inheritance Exception Evolution

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Replace the earlier intent-inference line with a simpler executable rule: a `v0.3` basin tree inherits `v0.3` into descendants by default, and any `0.1` descendant under that tree must be an explicit exception with a structured reason.
**Depends on:** `interpretation:interpretation-regime-intent-selection-validation-synthesis-qingxu`

## Purpose

The first validation round showed that asking the CLI to infer `v0.3` from proposal language was too loose. This evolution makes the rule structural instead of interpretive: once a basin tree is in `v0.3`, descendant basins should also be `v0.3` unless an operator declares a narrow lightweight exception.

## PROPOSAL

- proposed continuation:
  - change `add-refinement` so child regime defaults to inherited parent regime instead of always defaulting to `0.1`
  - when the parent basin is `0.3`, creating a `0.1` child must require an explicit exception path
  - constrain that exception to a small structured reason set:
    - `semantic-narrowing-only`
    - `temporary-design-scratchpad`
    - `historical-record-only`
    - `non-ledger-sidecar`
  - record the parent regime, child regime, inheritance mode, and any exception reason in the child trace
  - add lint support so a `0.3` parent with a `0.1` child and no recorded exception is flagged
- why this over alternatives:
  - it removes most of the guesswork from the earlier proposal
  - it matches the real distinction surfaced in the experiments:
    - `v0.1` supports lightweight linear progression
    - `v0.3` signals live subtree geometry where returnability and visible activity matter
  - it keeps a narrow escape hatch for semantic-only children without making silent convenience the default
- expected effect on coherence:
  - descendant structure will follow tree regime unless a lightweight exception is stated explicitly
  - replay and comparison claims will be less likely to drift away from the actual structure used to test them
- expected effect on returnability:
  - a re-entrant operator will be able to tell whether a child is part of the live `v0.3` subtree or a declared lightweight sidecar
  - explicit exception categories keep that decision readable without turning it into free-form commentary
- likely validation questions:
  - is inheritance-by-default under `v0.3` strong enough to prevent convenience drift?
  - are the exception categories narrow enough to preserve the rule without trapping legitimate semantic sidecars?

## Validation state

- implementation links:
  - `implementation-regime-inheritance-default-and-exception-qingxu.md`
- positive validation links:
  - `validation-regime-inheritance-engineering-engineer.md`
  - `validation-regime-inheritance-currency-mechanism-design-critic.md`
  - `validation-regime-inheritance-governance-protocol-governance-critic.md`
  - `validation-regime-inheritance-legibility-ux-engineer.md`
  - `validation-regime-inheritance-implementation-engineering-engineer.md`
  - `validation-regime-inheritance-implementation-currency-mechanism-design-critic.md`
  - `validation-regime-inheritance-implementation-governance-protocol-governance-critic.md`
  - `validation-regime-inheritance-implementation-legibility-ux-engineer.md`
- contradictory validation links:
- current acceptance state: supported-local
