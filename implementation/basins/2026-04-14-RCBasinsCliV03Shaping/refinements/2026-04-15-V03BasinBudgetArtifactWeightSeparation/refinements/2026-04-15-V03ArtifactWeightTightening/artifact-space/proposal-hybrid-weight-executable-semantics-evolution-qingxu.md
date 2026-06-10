# Proposal: Hybrid Weight Executable Semantics Evolution

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Evolve the hybrid weight proposal into an executable local rule set that resolves the remaining open-phase, normalization, tie, and zero-state details without widening governance.
**Depends on:** `proposal-artifact-weight-tightening-hybrid-evolution-qingxu.md`, `interpretation-hybrid-evolution-validation-synthesis-qingxu.md`

## Purpose

Treat the last five blockers as a narrow executable-semantics pass. The goal is not to redesign the model again, but to pin down enough behavior that the next PH-3 line can judge whether implementation is finally justified.

## PROPOSAL

- proposed continuation:
  - keep the already surviving boundaries:
    - artifact weight is strictly basin-local
    - artifact weight is not comparable across basins
    - `weight = 0` means present, currently unselected, structurally archived, and reweightable later
  - sharpen owner authority:
    - the basin owner may directly set local artifact weights during basin evolution
    - those weights are explicitly a basin-local exploratory guidance signal
    - they do not represent truth, merit, cross-basin value, or consensus
    - they only express current local attention preference for rerun and inquiry ordering
  - sharpen the open-phase update rule:
    - weights may be set directly by the basin owner
    - no conservation rule applies to artifact weights while the basin is open
    - open-phase weights are used only as local ranked shares
  - sharpen normalization:
    - the CLI may normalize current local weights into a partition at any time when explicitly requested
    - normalization maps current weights proportionally onto a partition
    - if all weights are `0`, normalization leaves them all at `0`
  - sharpen tie handling:
    - artifacts with equal weight form the same local bucket
    - bucket order preserves last-updated order
  - sharpen zero handling at normalization:
    - `0` remains `0`
    - zero-weight artifacts remain present in the final normalized view
  - keep state semantics simple:
    - no new closure label or phase label is introduced
    - basin status labels already describe basin state
    - normalization is just an explicit CLI operation over the current local weights
- why this over alternatives:
  - the previous hybrid proposal survived in overall shape but still blocked on executable details
  - direct owner-set exploratory guidance is simpler than inventing premature voting semantics
  - proportional normalization is the simplest deterministic mapping from live weights to a partition view
  - keeping normalization as an explicit operation avoids adding another state machine on top of existing basin labels
- expected effect on coherence:
  - make the hybrid model executable without widening into cross-basin comparison, consensus claims, or new governance layers
  - preserve the descriptive status of artifact weights while making normalization deterministic
- expected effect on returnability:
  - later readers should be able to recover:
    - why live weights changed
    - how equal-weight buckets are ordered
    - how normalized views were produced
  - zero-weight artifacts should remain visible as retained archival elements rather than falling out of the local picture
- likely validation questions:
  - does direct owner-set exploratory guidance stay local enough to avoid hidden authority or prestige drift?
  - is proportional normalization now sharp enough to count as an executable rule?
  - does preserving last-updated order inside equal-weight buckets remain legible enough for rerun use?
  - does keeping normalization as a plain CLI operation avoid unnecessary lifecycle complexity?

## Validation state

- implementation links:
- positive validation links:
  - `validation-executable-semantics-engineering-engineer.md`
  - `validation-executable-semantics-conservation-mathematician.md`
  - `validation-executable-semantics-currency-mechanism-design-critic.md`
  - `validation-executable-semantics-legibility-ux-engineer.md`
  - `validation-executable-semantics-governance-protocol-governance-critic.md`
- contradictory validation links:
- current acceptance state: implementation-candidate-local
