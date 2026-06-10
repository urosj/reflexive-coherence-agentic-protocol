# Validation: Weight Semantics Wording Ux

**Agent:** UX Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Test whether the proposed wording for divergent `weight` is legible enough for re-entry operators and resistant enough to misreading that it can function as a canonical meaning line.
**Depends on:** `proposal-weight-semantics-tightening-qingxu.md`

## Purpose

Check the wording rather than the mechanics. The live problem in this basin is that `descriptive structural emphasis` still sounds abstract and can easily be over-read as importance, ranking, or merit. The wording now needs to make the field feel budget-like and structural at first read, not score-like.

## VALIDATION

- what was checked:
  - whether the phrase `descriptive structural emphasis` reads clearly enough for a later operator who did not follow the whole basin history
  - whether the positive meaning of divergent `weight` feels budget-like rather than prestige-like
  - whether a more canonical phrase can reduce re-entry ambiguity without widening behavior
- how it was checked:
  - read the proposal as a re-entry operator rather than as the original author
  - checked which phrases naturally invite the wrong reading:
    - importance
    - ranking
    - emphasis as merit
  - compared those readings against a simpler wording candidate tied directly to budget
- observed effect on coherence:
  - positive:
    - the proposal already blocks the wrong meanings explicitly
    - it keeps the slice in design space and does not ask for new behavior
  - mixed:
    - `descriptive structural emphasis` still invites over-reading because `emphasis` sounds like importance rather than trace
    - the wording does not immediately tell a fresh reader that the quantity is still in the budget family rather than in a score family
- observed effect on returnability:
  - positive:
    - a canonical phrase tied to budget would make re-entry cheaper than the current abstract wording
  - mixed:
    - with the current wording, a later reader still has to infer whether the field is a kind of importance weight, and that reintroduces reconstruction cost
- observed fit or mismatch:
  - fit:
    - the proposal is correct to keep the meaning descriptive-only
    - the field should still read as a quantity in the budget family
  - mismatch:
    - the current positive phrase is too generic
    - for UX/readability purposes, `weight` should be glossed with a phrase like `edge-local budget trace`
    - `budget trace` reads as residual/use-derived carry, not as score, rank, or generic weighted importance
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - the proposal survives and the wording can be tightened locally without more behavior
  - the current phrase should be replaced
  - the strongest canonical wording from a legibility perspective is:
    - divergent `weight` means an `edge-local budget trace`
  - that phrase works because it signals:
    - edge-local
    - still budget-like
    - trace of use rather than merit or rank
