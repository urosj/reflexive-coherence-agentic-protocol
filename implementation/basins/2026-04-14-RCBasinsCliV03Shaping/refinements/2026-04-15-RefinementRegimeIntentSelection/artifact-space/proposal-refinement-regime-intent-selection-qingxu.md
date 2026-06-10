# Proposal: Refinement Regime Intent Selection

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Shape an explicit, intention-sensitive rule for choosing `0.1` versus `0.3` when opening a refinement basin, so replay and returnability work does not silently fall back to the lightweight regime by convenience.
**Depends on:** `../../artifact-space/implementation-basin-budget-artifact-weight-split-qingxu.md`

## Purpose

The current `add-refinement` behavior defaults the child basin itself to `0.1` even when the parent is a live `0.3` basin. That is too easy to misuse: it lets convenience override basin purpose. This refinement exists to decide how regime choice should be made explicit, justified, and checked against the stated intent of the new child.

## PROPOSAL

- proposed continuation:
  - add explicit refinement-regime selection to the implementation line instead of leaving child-basin regime at an implicit default
  - require the opening move to carry a short regime reason, such as semantic narrowing only versus replay and visible activity geometry
  - add mismatch detection so a child opened as `0.1` is warned or blocked when its own purpose clearly points toward `v0.3`
- why this over alternatives:
  - inheriting the parent regime automatically is too blunt because not every child under a `v0.3` parent needs live budget or weight geometry
  - keeping the silent default repeats the exact convenience-driven miss the research replay branch exposed
  - adding an explicit choice plus justification keeps the decision local and auditable without forcing every refinement into the heavier regime
- expected effect on coherence:
  - child-basin regime will follow stated purpose more reliably
  - replay, re-entry, and visible-activity claims will stop drifting away from the actual structure used to test them
- expected effect on returnability:
  - later operators will be able to see why a child was opened as `0.1` or `0.3` instead of reconstructing that decision from surrounding discussion
  - experimental proof claims will become easier to trust because the structure will match the declared intent more often
- likely validation questions:
  - does explicit choice plus reason genuinely prevent convenience drift, or does it only make the drift more visible?
  - should mismatch detection be warning-only, or should some purpose/regime contradictions become structural errors?

## Validation state

- implementation links:
- positive validation links:
  - `validation-regime-intent-selection-engineering-engineer.md`
  - `validation-regime-intent-selection-governance-protocol-governance-critic.md`
  - `validation-regime-intent-selection-legibility-ux-engineer.md`
- contradictory validation links:
  - `validation-regime-intent-selection-currency-mechanism-design-critic.md`
- current acceptance state: refine-before-implementation
