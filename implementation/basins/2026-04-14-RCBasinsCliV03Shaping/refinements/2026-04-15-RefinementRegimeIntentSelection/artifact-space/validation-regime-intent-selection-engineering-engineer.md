# Validation: Regime Intent Selection Engineering

**Agent:** Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether explicit refinement-regime selection, recorded reason, and mismatch detection are concrete enough to become an implementation-ready change to `add-refinement`.
**Depends on:** `proposal-refinement-regime-intent-selection-qingxu.md`

## Purpose

Check whether the proposal has crossed from diagnosis into executable design. The research retrospective exposed a real implementation gap; this validation tests whether the current proposal is specific enough to patch the CLI and validation surfaces without introducing a vague new governance layer.

## VALIDATION

- what was checked:
  - whether the proposal’s explicit regime selection can be expressed in the current `add-refinement` surface
  - whether regime reason and mismatch detection are concrete enough to persist and test
  - whether the current implementation actually contains the silent convenience path the proposal names
- how it was checked:
  - compared the proposal against the research retrospective
  - checked the current `add_refinement` implementation in `implementation/src/rc_basins_cli.py`
  - checked whether any current child-basin creation path records a chosen regime or a regime reason
- observed effect on coherence:
  - positive: the proposal targets the real structural miss rather than reframing it as a domain-specific semantic problem
  - mixed: the direction is coherent, but the implementation surface is still underspecified
- observed effect on returnability:
  - explicit regime choice and persisted reason would improve later re-entry because operators could see why a child was opened as `0.1` or `0.3`
  - until those fields exist in the CLI and basin trace, that gain is only aspirational
- observed fit or mismatch:
  - fit: the proposal correctly identifies the silent default path in `add-refinement` as the mechanism failure
  - mismatch: it does not yet specify the actual CLI/API field, persistence path, or regression boundary tightly enough to implement
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - valid as a design direction
  - blocked as an implementation-ready change until these conditions are added:
    - explicit child regime field on `add-refinement`
    - required recorded regime reason
    - purpose-versus-regime validation path
    - regression tests for both `0.1` and `0.3` child opening under a `0.3` parent
