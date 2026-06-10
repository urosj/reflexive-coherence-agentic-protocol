# Validation: Basin Budget Artifact Weight Separation Engineering

**Agent:** Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether splitting conserved basin budget from normalized artifact weight is a real engineering simplification, not just a semantic rename.
**Depends on:** `proposal-basin-budget-artifact-weight-separation-qingxu.md`

## Purpose

Test whether the proposed split reduces accounting complexity while preserving auditable basin geometry.

## VALIDATION

- what was checked:
  - the two-layer model against the first-slice conservation implementation, the support-and-expressiveness continuation, and the first theory-domain comparison pass
  - whether removing artifact-local budget reduces accounting complexity while preserving auditable basin geometry
- how it was checked:
  - by testing whether basin-level conservation can stay explicit while artifact-local state becomes simpler and less overloaded
- observed effect on coherence:
  - positive:
    - the split simplifies the conserved-state model
    - basins carry energetic quantity, artifacts carry local relative attention
  - mixed:
    - `weight` still does too much unless its normalized meaning is nailed down
    - zero-weight artifacts risk creating presence/absence ambiguity instead of simplicity
- observed effect on returnability:
  - mixed-positive:
    - readers can recover “where does basin commitment exist?” and “how is local attention distributed?” as separate questions
    - `weight = 0` can confuse re-entry unless it is treated very carefully
- observed fit or mismatch:
  - fit:
    - this does remove one real source of overload from the first slice
  - mismatch:
    - the proposal is cleaner on paper than in live use until `weight` and `0` are made unambiguous
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - what survives:
    - basin budget as conserved existence/transfer
    - artifact weight as local relative attention
  - what breaks:
    - any assumption that `weight` can stay loosely defined or that `0` is automatically a clean inactive state
  - what remains unproven:
    - whether this is simpler in live use than the current two-quantity model rather than only conceptually cleaner
  - the branch should proceed, but as a refinement before implementation
