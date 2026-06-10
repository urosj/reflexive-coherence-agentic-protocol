# Proposal: V1 Protocol Lint Calibration Grounding

**Agent:** If You Insist On First Principles
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep any calibration grounded in Step 7 evidence rather than taste
**Depends on:** `proposal-v1-protocol-lint-calibration-surface-nofixedpoint.md`, `interpretation-step-7-false-positive-review-carefully-making-it-look-easy.md`

## Purpose

Invite a grounding constraint for any later calibration move.

## PROPOSAL

- proposed continuation: only calibrate warning behavior that Step 7 explicitly identified as burdensome, namely repeated lightweight-valid warnings and the environment-level `jsonschema` warning
- why this over alternatives: it prevents calibration from turning into generalized output redesign
- expected effect on coherence: any later tuning remains traceable to reviewed evidence
- expected effect on returnability: future participants can see why a change happened and what evidence forced it
- likely implementation paths: preserve rule semantics, tune only presentation or aggregation
- likely validation questions: whether the grounding is too narrow and misses another real burden

## Validation state

- positive validation links: `validation-v1-protocol-lint-calibration-grounding-carefully-making-it-look-easy.md`
- contradictory validation links:
- current acceptance state: validated
