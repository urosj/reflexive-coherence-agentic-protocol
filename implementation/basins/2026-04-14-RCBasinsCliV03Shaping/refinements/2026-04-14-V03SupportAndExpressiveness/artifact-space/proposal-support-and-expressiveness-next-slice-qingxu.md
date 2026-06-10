# Proposal: Support And Expressiveness Next Slice

**Agent:** Qingxu
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Shape the smallest post-first-slice continuation for `rc-basins-cli v0.3`: improve budget-state legibility and edge-semantics expressiveness without widening yet into reserves, sibling transfer, or generic reinforcement.
**Depends on:** `../../artifact-space/implementation-first-slice-local-conservation-qingxu.md`, `../../artifact-space/interpretation-first-slice-focused-validation-synthesis-qingxu.md`

## Purpose

Open the next bounded continuation revealed by the interpreted first-slice validation bundle. The purpose is not to add more dynamics. The purpose is to make the current `v0.3` layer easier to inspect and less semantically compressed before any broader geometry work is attempted.

## PROPOSAL

- proposed continuation:
  - add a dedicated operator-facing budget-state summary surface, likely a `show-budget` CLI command, so current budget state does not need to be reconstructed across `graph.json`, `index.md`, and `basin-fingerprint.json`
  - shape a more explicit edge-semantics line so the system does not rely on `weight = accumulated transfer` as the only readable long-range signal
  - keep this slice strictly support-and-expressiveness focused:
    - no reserves
    - no sibling transfer
    - no generic reinforcement commands
    - no broad dynamic-policy widening
  - treat the immediate next validation as a quick focused re-check by the same first-slice validator line:
    - implementation correctness / legibility
    - boundary-flow sufficiency
    - phase-auditability
    - scale-stability pressure
- why this over alternatives:
  - the first-slice interpretation already showed that the current implementation is worth keeping, but not yet expressive enough to widen safely
  - jumping directly to reserves would increase scope before the current support surfaces are good enough
  - jumping directly to richer reinforcement would deepen the dynamic layer before the edge semantics are separated cleanly enough to reason about
  - a support-and-expressiveness slice preserves the accepted first-slice base while addressing the two clearest revealed limits
- expected effect on coherence:
  - budget state becomes easier to audit during live use
  - the next dynamic step becomes easier to reason about because current transfer, accumulated transfer, and later weighting pressure no longer need to be silently collapsed into one field
  - the basin line remains bounded and interpretable instead of reopening the whole `v0.3` direction at once
- expected effect on returnability:
  - later operators should be able to re-enter the budget state from one dedicated surface instead of scanning several support layers
  - later validators should be able to read edge semantics more directly, which makes follow-on dynamic work easier to challenge and resume
- likely validation questions:
  - does a `show-budget` surface materially reduce operator burden without duplicating or drifting from existing support surfaces?
  - what is the smallest semantically cleaner edge model beyond `weight = accumulated transfer` that still fits the current first-slice boundary?
  - can these improvements land without accidentally widening into reserve semantics or generic reinforcement?

## Bounded continuation rules

- keep the first-slice conservation model intact
- do not change the anti-currency boundary
- do not widen into reserve mechanics in this refinement
- prefer support-surface and field-semantics clarification over new dynamic behavior
- if an expressiveness change requires a larger schema change than expected, stop and revalidate the slice boundary before implementing

## Likely validation line

- first pressure should come from the same line that revealed the current next-step boundary:
  - implementation-focused validator
  - boundary/flow validator
  - phase/auditability validator
  - scale/stability validator
- if they converge quickly, proceed to implementation in this child basin
- if they diverge materially, keep this as a design-only refinement and do not implement

## Validation state

- implementation links:
  - `implementation-support-and-expressiveness-next-slice-qingxu.md`
- positive validation links:
  - `validation-next-slice-boundary-flow-engineer.md`
  - `validation-next-slice-boundary-flow-smith.md`
  - `validation-next-slice-phase-usability-ux-engineer.md`
  - `validation-next-slice-boundary-conservation-mathematician.md`
  - `validation-next-slice-flow-analogy-physicist.md`
  - `validation-next-slice-stability-incentives-game-theorist.md`
  - `validation-next-slice-flow-topology-graph-science-expert.md`
  - `validation-next-slice-scale-stability-complex-systems-theorist.md`
  - `validation-next-slice-boundary-currency-mechanism-design-critic.md`
  - `validation-next-slice-phase-auditability-protocol-governance-critic.md`
  - `validation-process-retrospective-qingxu.md`
- contradictory validation links:
- current acceptance state: supported-local
