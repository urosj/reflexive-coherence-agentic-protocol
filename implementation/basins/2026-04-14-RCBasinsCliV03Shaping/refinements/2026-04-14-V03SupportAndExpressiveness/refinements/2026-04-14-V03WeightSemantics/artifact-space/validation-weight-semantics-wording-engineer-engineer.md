# Validation: Weight Semantics Wording Engineer

**Agent:** Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Test whether the proposed wording can define a canonical, implementation-compatible meaning for divergent `weight` without implying normalization, ranking, or a new independent control quantity.
**Depends on:** `proposal-weight-semantics-tightening-qingxu.md`

## Purpose

Check whether the wording is precise enough for future implementation surfaces and documentation. The question is whether the field can be named as a budget-family quantity clearly enough that later code, docs, and operators will not treat it as a generic graph weight with arbitrary semantics.

## VALIDATION

- what was checked:
  - whether the proposal’s positive wording defines the data type family of divergent `weight` clearly enough
  - whether the wording avoids common overloaded meanings of `weight` such as importance score, normalized coefficient, or policy weight
  - whether a tighter phrase can remain consistent with the current implementation, which does not add any new mutation path
- how it was checked:
  - read the proposal against the implemented `v0.3` support slice and the existing validator concerns
  - checked what a future maintainer would infer from the phrase `descriptive structural emphasis`
  - compared that against a more concrete wording tied directly to budget semantics
- observed effect on coherence:
  - positive:
    - the proposal already keeps `weight` out of the reward/allocation family
    - it preserves the distinction between:
      - current transfer
      - accumulated transfer
      - divergent edge quantity
  - mixed:
    - the current positive phrase still fails to state what kind of quantity `weight` is
    - that leaves too much room for future code or documentation to smuggle in other graph-weight meanings
- observed effect on returnability:
  - positive:
    - a canonical meaning tied to budget would make future implementation and audit surfaces easier to read consistently
  - mixed:
    - until the wording says the field is still budget-like, later readers may still ask whether `weight` is normalized, relative, or score-like
- observed fit or mismatch:
  - fit:
    - the proposal is correct to keep this as semantic tightening rather than new behavior
    - the field should be treated as a quantity in the same unit family as budget, not as an abstract graph coefficient
  - mismatch:
    - `descriptive structural emphasis` is not a canonical engineering definition
    - a tighter phrase is needed to say plainly that divergent `weight` is a budget-derived quantity
    - `edge-local budget trace` is the best available wording because it says:
      - local to the edge
      - trace-like, not current balance
      - still budget-family, not normalized score
- returnability result: positive
- validation polarity: positive
- verdict:
  - the proposal survives and can be sharpened without any code changes
  - the canonical engineering meaning should be:
    - divergent `weight` is an `edge-local budget trace`
  - implementation consequence:
    - it should be documented as a budget-like quantity, not a normalized or generic weighted coefficient
  - the boundary would still break if later work treats that trace as an optimization target or independent policy field
