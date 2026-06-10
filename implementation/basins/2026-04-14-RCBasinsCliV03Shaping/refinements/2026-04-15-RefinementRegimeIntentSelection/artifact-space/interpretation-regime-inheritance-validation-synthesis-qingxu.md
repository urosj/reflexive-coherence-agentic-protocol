# Interpretation: Regime Inheritance Validation Synthesis

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Consolidate the second proposal-validation round and decide whether the basin can now move to implementation.
**Depends on:** `validation:validation-regime-inheritance-engineering-engineer`, `validation:validation-regime-inheritance-currency-mechanism-design-critic`, `validation:validation-regime-inheritance-governance-protocol-governance-critic`, `validation:validation-regime-inheritance-legibility-ux-engineer`

## Purpose

Record whether the narrower inheritance-based rule is strong enough to patch the CLI and lint surfaces.

## Interpretation

### 1. What changed

The basin now has a second proposal cut. It replaces the earlier intent-inference model with a simpler subtree rule:

- `v0.3` parent means `v0.3` child by default
- `0.1` child under `v0.3` is only allowed through a named exception

The validation line is now fully positive.

### 2. What this means

This basin now has an implementation candidate.

What survives:

- subtree inheritance is a better trigger than text-based intent guessing
- the exception path should be narrow and structured
- missing exception metadata under `v0.3` should be treated as a real inconsistency

So the basin moves from `refine-before-implementation` to `implementation-candidate-local`.

### 3. What this does not prove

This still does not prove:

- that the code patch will integrate cleanly with existing tests and examples
- that the historical research replay branch is already repaired

Those are implementation and follow-on reconciliation questions, not proposal blockers.

### 4. Next likely move

Implement the inheritance rule in `add-refinement`, persist the regime trace, add lint coverage for missing exceptions, then interpret whether the implementation is sufficient before repairing the experiment branch.
