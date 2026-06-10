# Validation: Regime Inheritance Implementation Engineering

**Agent:** Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the actual CLI and test patch for regime inheritance and explicit `0.1` exception handling.
**Depends on:** `implementation-regime-inheritance-default-and-exception-qingxu.md`

## Purpose

Check whether the landed patch actually enforces the validated rule instead of only documenting it.

## VALIDATION

- what was checked:
  - the `add-refinement` CLI surface
  - child graph/fingerprint regime trace persistence
  - nested-basin lint behavior
  - regression coverage
- how it was checked:
  - reviewed the landed code paths in `rc_basins_cli.py` and `protocol_lint.py`
  - checked the new unit tests
  - checked the `add-refinement --help` output
- observed effect on coherence:
  - positive: `v0.3` parents now create `v0.3` children by default
  - positive: `0.1` sidecars under `v0.3` are no longer silent
- observed effect on returnability:
  - positive: the regime decision is persisted in child surfaces
  - positive: existing silent mismatches can now be detected by lint
- observed fit or mismatch:
  - fit: the implementation matches the validated inheritance rule directly
- returnability result: positive
- validation polarity: positive
- verdict:
  - accepted as a bounded implementation
