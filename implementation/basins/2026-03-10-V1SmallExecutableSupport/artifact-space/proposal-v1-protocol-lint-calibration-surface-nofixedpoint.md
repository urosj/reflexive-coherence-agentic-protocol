# Proposal: V1 Protocol Lint Calibration Surface

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Open a bounded calibration field for warning repetition and environment-warning handling after the Step 7 review baseline
**Depends on:** `proposal-v1-protocol-lint-false-positive-review-nofixedpoint.md`, `validation-v1-protocol-lint-false-positive-review-carefully-making-it-look-easy.md`, `interpretation-step-7-false-positive-review-carefully-making-it-look-easy.md`, `../../src/protocol_lint.py`

## Purpose

Invite a bounded calibration field now that Step 7 has established a concrete warning-density baseline and identified a real usability question.

## Invitation

- what participation is being invited: proposals about how to reduce warning burden without weakening structural detection
- why this invitation matters now: Step 7 concluded that warning repetition is not a correctness failure, but may still be a usability burden worth calibrating
- what should remain open: whether the best next move is grouping, de-duplication, environment-warning reframing, or no change

## INTENT

- tension: `v1-protocol-lint-false-positive-calibration`
- target artifact or direction: a bounded calibration field for the current warning profile
- success condition: the basin has explicit proposal angles for calibration before any code tuning is attempted

## BOUNDARY

- invariants: preserve Step 5 and Step 6 structural detection behavior, keep error semantics stable, and avoid silent suppression of real drift
- hard no: broad linter redesign, rule deletion, or calibration by intuition alone
- allowed probes: output grouping, repeated-warning collapse, environment-warning presentation, review ordering

## Geometry links

- incoming from: Step 7 proposal, validation, and interpretation
- outgoing to: bounded calibration proposals and later validation of whether tuning is needed at all
- neighboring artifacts: `index.md`, `../iteration-34.md`, `../basin-fingerprint.json`
- identities involved: `No Fixed Point`, `If You Insist On First Principles`, `We Can Probably Build That`, `This Should Feel Easier To Enter`, `Remind Me What Problem We Are Solving`
- why these links matter: calibration should begin as a visible field of alternatives, not as a hidden direct code edit

## Relation role

- responds to: `interpretation-step-7-false-positive-review-carefully-making-it-look-easy.md`
- relation type: extends
- backlink expected in: `index.md`, `iteration-35.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `interpretation-step-7-false-positive-review-carefully-making-it-look-easy.md`
- upstream artifacts read: Step 7 proposal and validation, `../../src/protocol_lint.py`, the earlier self-run showing `21` warnings on this basin
- neighboring validations / alternatives / counter-proposals read: no calibration proposals exist yet
- why this chain was enough: Step 7 already localized the potential burden precisely enough to open a bounded design field

## Tension pressure

- named tension basin: `v1-protocol-lint-false-positive-calibration`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: moderate and focused

## Derivation

- source artifact(s): the Step 7 interpretation and the current warning profile on this basin
- source concept(s) / principle(s) / invariant(s): review before change, bounded calibration, preserve structural signal while reducing unnecessary review burden
- decision rule: once warning repetition is named as a potential burden, open explicit bounded alternatives before proposing any code edit
- alternatives considered: do nothing; open one direct calibration proposal only
- chosen proposal because: the calibration question still has several plausible shapes and should be explored visibly first

## PROPOSAL

- proposed continuation: open a bounded multi-persona proposal field for calibration, then validate whether any one of the proposed changes is actually needed
- why this over alternatives: it keeps tuning exploratory and returnable rather than collapsing too early into a single fix
- expected effect on coherence: calibration remains connected to Step 7 evidence instead of drifting into style preference
- expected effect on returnability: later readers can see which calibration dimensions were considered and which were rejected
- likely implementation paths: no implementation yet; only proposal exploration
- likely validation questions: whether any calibration is truly needed, and if so which smallest change preserves signal best

## Validation state

- positive validation links: `validation-v1-protocol-lint-calibration-surface-carefully-making-it-look-easy.md`
- contradictory validation links:
- current acceptance state: validated
