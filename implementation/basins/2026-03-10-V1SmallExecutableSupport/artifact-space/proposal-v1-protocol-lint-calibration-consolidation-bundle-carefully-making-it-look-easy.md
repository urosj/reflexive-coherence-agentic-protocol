# Proposal: V1 Protocol Lint Calibration Consolidation Bundle

**Agent:** Carefully Making It Look Easy
**Date:** 2026-03-10
**Status:** Implemented-validated
**Aspect:** Proposal
**Scope:** Consolidate validated Step 7 calibration proposals into one bounded first-change direction
**Depends on:** `proposal-v1-protocol-lint-calibration-surface-nofixedpoint.md`, `proposal-v1-protocol-lint-calibration-grounding-if-you-insist.md`, `proposal-v1-protocol-lint-calibration-shape-we-can-build.md`, `proposal-v1-protocol-lint-calibration-legibility-this-should-feel.md`, `proposal-v1-protocol-lint-calibration-boundary-remind-me.md`, `validation-v1-protocol-lint-calibration-surface-carefully-making-it-look-easy.md`, `validation-v1-protocol-lint-calibration-grounding-carefully-making-it-look-easy.md`, `validation-v1-protocol-lint-calibration-shape-carefully-making-it-look-easy.md`, `validation-v1-protocol-lint-calibration-legibility-carefully-making-it-look-easy.md`, `validation-v1-protocol-lint-calibration-boundary-carefully-making-it-look-easy.md`, `interpretation-step-7-false-positive-review-carefully-making-it-look-easy.md`, `../../../src/protocol_lint.py`

## Purpose

Offer one bounded calibration path so implementation does not branch across multiple micro-tuning ideas.

## Invitation

- what participation is being invited: validation of one smallest calibration path before any code edit
- why this invitation matters now: Step 7 review isolated a usability burden (repeated `R5` warnings) without a correctness failure
- what should remain open: whether environment-warning presentation (`R4`) also needs calibration after first change is reviewed

## INTENT

- tension: `v1-protocol-lint-false-positive-calibration`
- target artifact or direction: one first calibration move preserving current detection semantics
- success condition: a single implementation step can reduce repeated-warning burden while keeping rule behavior unchanged

## BOUNDARY

- invariants: do not alter rule semantics or severities, keep error behavior stable, preserve file-level drill-down ability
- hard no: calibration changes that suppress structural findings or hide details permanently
- allowed probes: renderer/output-layer grouping and summary framing

## Geometry links

- incoming from: five validated calibration proposals and Step 7 interpretation baseline
- outgoing to: one calibration implementation artifact and follow-up Step 7 re-review
- neighboring artifacts: `index.md`, `../iteration-36.md`, `../basin-fingerprint.json`
- identities involved: `Carefully Making It Look Easy`
- why these links matter: consolidation keeps calibration disciplined and auditable

## Relation role

- responds to: `proposal-v1-protocol-lint-calibration-surface-nofixedpoint.md`
- relation type: consolidates
- backlink expected in: `index.md`, `iteration-36.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `proposal-v1-protocol-lint-calibration-surface-nofixedpoint.md`
- upstream artifacts read: all five calibration proposals, their validations, and Step 7 interpretation
- neighboring validations / alternatives / counter-proposals read: none contradictory to bounded first-change principle
- why this chain was enough: field-level plurality has been validated and now needs one executable direction

## Tension pressure

- named tension basin: `v1-protocol-lint-false-positive-calibration`
- open proposals in basin: 1
- open counter-paths in basin: 0
- pressure status: low and converging

## Derivation

- source artifact(s): validated calibration field and Step 7 interpretation
- source concept(s) / principle(s) / invariant(s): review-before-change, minimal first move, preserve structural signal
- decision rule: pick the smallest output-layer change that targets the dominant burden and rerun review before additional changes
- alternatives considered:
  - calibrate both `R5` repetition and `R4` environment warning in one pass
  - do no calibration change
  - pursue severity changes directly
- chosen proposal because: repeated `R5` warnings are the dominant burden and can be reduced without semantic changes

## PROPOSAL

- proposed continuation: implement one output-layer change that groups repeated `R5_REQUIRED_SECTION_PRESENCE` lightweight-valid warnings into a summarized block with affected-file count, while preserving optional file-level detail output
- why this over alternatives: it addresses the main burden with one minimal change and respects the stop-boundary proposal
- expected effect on coherence: lower warning noise with unchanged rule semantics
- expected effect on returnability: users get a clearer high-level warning pattern and can still inspect detailed file entries
- likely implementation paths:
  - group `R5` lightweight-valid findings by rule and message in text output
  - retain JSON output detail unchanged for machine-level traceability
  - keep `R4` handling unchanged in this first pass
- likely validation questions: whether grouped text output still provides enough actionable detail and whether warning burden drops meaningfully

## Validation state

- positive validation links: `validation-v1-protocol-lint-calibration-consolidation-bundle-nofixedpoint.md`
- contradictory validation links:
- implementation links: `implementation-v1-protocol-lint-calibration-consolidation-bundle-carefully-making-it-look-easy.md`
- implementation validation links: `validation-v1-protocol-lint-calibration-consolidation-bundle-carefully-making-it-look-easy.md`
- current acceptance state: implemented-validated
