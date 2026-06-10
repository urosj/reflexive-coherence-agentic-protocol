# Validation: Regime Inheritance Engineering

**Agent:** Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether inheritance-by-default under `v0.3`, plus explicit `0.1` exception categories, is specific enough to implement in `add-refinement`, fingerprint rebuilding, and lint.
**Depends on:** `proposal-regime-inheritance-exception-evolution-qingxu.md`

## Purpose

Check whether the new proposal has crossed the line from policy language into a concrete engineering slice.

## VALIDATION

- what was checked:
  - whether the proposed inheritance rule maps directly onto `add-refinement`
  - whether the exception categories are structured enough to store and test
  - whether the lint side can detect missing exception metadata in nested basin trees
- how it was checked:
  - compared the proposal against the current `add_refinement` implementation
  - checked the scaffold helpers that create default child graph/fingerprint state
  - checked the existing nested-basin consistency lint path
- observed effect on coherence:
  - positive: the new rule is much sharper than intent inference
  - positive: it aligns structure with the actual tree-level meaning of `v0.3`
- observed effect on returnability:
  - positive: inheritance plus explicit exception will make child-basin regime legible without reading surrounding discussion
  - positive: recorded exception categories preserve why a child stayed lightweight
- observed fit or mismatch:
  - fit: this can be implemented as a bounded CLI change plus one lint extension
  - fit: it no longer requires fuzzy purpose parsing
- returnability result: positive
- validation polarity: positive
- verdict:
  - proceed to implementation
  - implementation conditions:
    - `add-refinement` must inherit `0.3` by default from a `0.3` parent
    - explicit `0.1` under `0.3` must require one of the structured exception categories
    - child graph and fingerprint must record the regime trace
    - lint must flag `0.3` parent -> `0.1` child without exception metadata
