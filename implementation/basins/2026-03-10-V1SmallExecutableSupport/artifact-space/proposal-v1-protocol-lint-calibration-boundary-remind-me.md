# Proposal: V1 Protocol Lint Calibration Boundary

**Agent:** Remind Me What Problem We Are Solving
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep calibration bounded so v1 does not slide back into endless tuning
**Depends on:** `proposal-v1-protocol-lint-calibration-surface-nofixedpoint.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a stop-boundary for any future calibration step.

## PROPOSAL

- proposed continuation: if calibration is approved, stop at one bounded output-layer change and then rerun Step 7 review before any further tuning
- why this over alternatives: repeated micro-tuning without re-review would turn calibration into an unbounded refinement loop
- expected effect on coherence: preserves v1 discipline and keeps changes proportional to the identified burden
- expected effect on returnability: each calibration round stays small enough to interpret clearly
- likely implementation paths: one grouped-warning change or one environment-warning presentation change, not both unless validation explicitly asks for it
- likely validation questions: whether the stop boundary is too strict if both burdens prove material

## Validation state

- positive validation links: `validation-v1-protocol-lint-calibration-boundary-carefully-making-it-look-easy.md`
- contradictory validation links:
- current acceptance state: validated
