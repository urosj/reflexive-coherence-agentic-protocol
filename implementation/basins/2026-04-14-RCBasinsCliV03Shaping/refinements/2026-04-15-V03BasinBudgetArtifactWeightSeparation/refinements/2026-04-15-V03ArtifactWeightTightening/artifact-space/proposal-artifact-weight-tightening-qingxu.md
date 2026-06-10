# Proposal: Artifact Weight Tightening

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Tighten artifact-weight semantics so the basin-budget / artifact-weight split can be revalidated without drifting into ranking ambiguity.
**Depends on:** `../../artifact-space/proposal-basin-budget-artifact-weight-separation-qingxu.md`, `../../artifact-space/interpretation-basin-budget-artifact-weight-separation-validation-synthesis-qingxu.md`

## Purpose

Turn the previous refinement’s blocking result into a narrower semantic test. The question here is not whether the split is good in general, but which artifact-weight semantics actually survive pressure well enough to become implementation candidates.

## PROPOSAL

- proposed continuation:
  - tighten artifact-weight semantics around four specific points:
    - locality
    - relative-share meaning
    - zero state
    - update authority
  - current preferred line for validation:
    - artifact weight is strictly basin-local
    - artifact weight is not comparable across basins
    - artifact weight means local relative share of attention inside a basin
    - on rerun or re-entry, the highest-share artifact is examined first
    - `weight = 0` means inactive for current local comparison, but still historically present in the graph
    - artifact weight updates are performed only by the basin owner in this first stage
  - explicitly defer for now:
    - multi-agent voting on weights
    - cross-basin weight comparison
    - automatic aggregation from many agents
- why this over alternatives:
  - the previous validation line already established that the split is real, but blocked implementation because artifact weight remained too loose
  - locality is the strongest immediate boundary because it prevents soft ranking across basins
  - relative-share meaning is preferable to generic bounded score because it gives the value a concrete local interpretation
  - owner-only updates keep the first stage legible and avoid premature governance complexity
- expected effect on coherence:
  - reduce ambiguity around what artifact weights mean
  - separate local ordering from global ranking more clearly
  - keep auditability without reintroducing conserved artifact quantities
- expected effect on returnability:
  - later readers should be able to tell:
    - which artifacts matter first inside this basin
    - without reading those shares as portable status across basins
  - zero-state wording should make inactive artifacts auditable without implying they vanished
- likely validation questions:
  - does strict locality actually block ranking drift, or does it only hide it?
  - is relative share precise enough, and does it require a partition rule?
  - is `weight = 0` coherent as inactive-but-still-auditable?
  - is owner-only updating a legitimate simplification, or does it create an unexamined authority bottleneck?

## Validation state

- implementation links:
- positive validation links:
  - `validation-artifact-weight-tightening-engineering-engineer.md`
  - `validation-artifact-weight-tightening-conservation-mathematician.md`
  - `validation-artifact-weight-tightening-currency-mechanism-design-critic.md`
  - `validation-artifact-weight-tightening-legibility-ux-engineer.md`
  - `validation-artifact-weight-tightening-governance-protocol-governance-critic.md`
- contradictory validation links:
- current acceptance state: refine-before-implementation
