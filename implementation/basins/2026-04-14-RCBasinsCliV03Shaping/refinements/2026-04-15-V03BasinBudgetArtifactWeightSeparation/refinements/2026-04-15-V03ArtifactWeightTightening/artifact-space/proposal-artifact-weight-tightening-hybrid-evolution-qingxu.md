# Proposal: Artifact Weight Tightening Hybrid Evolution

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Evolve the prior artifact-weight-tightening proposal into a sharper hybrid model that distinguishes in-progress ranked-share use from closure-time partitioning.
**Depends on:** `proposal-artifact-weight-tightening-qingxu.md`, `interpretation-artifact-weight-tightening-validation-synthesis-qingxu.md`

## Purpose

Treat the new decisions as an explicit evolution of the prior proposal rather than a replacement. The question is whether the hybrid model resolves the remaining semantic blockers well enough to justify a fresh PH-3 pass.

## PROPOSAL

- proposed continuation:
  - evolve the prior proposal into a hybrid model:
    - while the basin is evolving, artifact weights behave as ranked local shares
    - when the basin is closing, a dedicated CLI action can translate those ranked shares into a proper partition
  - keep the already surviving boundaries:
    - artifact weight is strictly basin-local
    - artifact weight is not comparable across basins
  - sharpen rerun semantics:
    - weights are an ordering signal only
    - the highest-share artifact is suggested first
    - zero-weight artifacts appear at the end
    - the agent doing the rerun may still inspect any artifact, including zero-weight ones
  - sharpen zero-state semantics:
    - `weight = 0` means present
    - not currently selected
    - structurally archived
    - reweightable later
  - sharpen update authority:
    - artifact weight updates are performed only by the basin owner in this first stage
    - the owner is executor of explicit local update semantics, not arbiter of truth or status
  - continue to defer:
    - multi-agent voting on weights
    - cross-basin weight comparison
    - automatic aggregation from many agents
- why this over alternatives:
  - the previous proposal survived locality and owner-only pressure but still blocked on exact share form and zero-state precision
  - the hybrid model preserves a lightweight in-progress editing experience
  - closure-time partitioning gives the closed basin a cleaner final state without forcing constant rebalancing during exploration
  - ordering-only rerun semantics prevents the weight field from pretending to dictate agent behavior
- expected effect on coherence:
  - preserve the surviving locality boundary
  - make the share form explicit enough to revalidate cleanly
  - separate exploratory weight adjustment from final closure normalization
- expected effect on returnability:
  - later readers should be able to distinguish:
    - how the basin evolved while open
    - and how its final local attention structure was normalized at closure
  - archived zero-weight artifacts should remain inspectable without being mistaken for deleted or absent artifacts
- likely validation questions:
  - is the hybrid ranked-share to partition transition coherent enough to justify the added rule?
  - does ordering-only rerun semantics remain useful without becoming too weak?
  - is `weight = 0` now precise enough as present-but-archived and reweightable later?
  - does owner-as-executor actually avoid the authority bottleneck, or only rename it?

## Validation state

- implementation links:
- positive validation links:
  - `validation-hybrid-evolution-engineering-engineer.md`
  - `validation-hybrid-evolution-conservation-mathematician.md`
  - `validation-hybrid-evolution-currency-mechanism-design-critic.md`
  - `validation-hybrid-evolution-legibility-ux-engineer.md`
  - `validation-hybrid-evolution-governance-protocol-governance-critic.md`
- contradictory validation links:
- current acceptance state: refine-before-implementation
