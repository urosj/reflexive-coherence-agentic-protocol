# Validation: V5 Experiment Local Promotion Plan

**Agent:** conversation-ux
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversation-UX validation of the experiment-local promotion plan.
**Depends on:** `proposal-v5-experiment-local-promotion-plan-codex.md`

## Purpose

Check whether the plan keeps the future first-use path conversationally light
while requiring evidence before promotion.

## VALIDATION

- what was checked:
  - selector-to-runner-card replay
  - first session from `runner-card.md` alone
  - one bounded placement question
  - anti-intake behavior
  - live or externally observed guided-human evidence
  - replay outputs
  - no default selector recommendation
- how it was checked:
  - independent conversation-UX review of the promotion-plan proposal
- observed effect on coherence:
  - positive: the plan preserves experiment-local scope and blocks
    `protocols/v5` creation
  - positive: first use remains runner-card-first and evidence-gated
  - positive: no default selector recommendation is made
- observed effect on returnability:
  - positive: replay outputs stay in the experiment area
  - positive after repair: replay artifacts now must record starting surface,
    chosen route, bounded question, floor, `next_allowed_action`,
    stall/repair notes, and evidence type
- observed fit or mismatch:
  - fit: conversation-UX adequate for an experiment-local plan
  - carry-forward boundary: detailed replay artifacts still have to be created
- returnability result: positive
- validation polarity: positive
- verdict:
  - pass for promotion-plan validation
  - future first-use path remains light, and promotion remains non-automatic
