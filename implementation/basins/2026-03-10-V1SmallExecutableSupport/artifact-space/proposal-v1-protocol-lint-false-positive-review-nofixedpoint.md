# Proposal: V1 Protocol Lint False-Positive Review

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Open Step 7 as a bounded false-positive and severity review using an already relatively coherent basin
**Depends on:** `implementation-v1-protocol-lint-replay-validation-nofixedpoint.md`, `validation-v1-protocol-lint-replay-validation-bundle-carefully-making-it-look-easy.md`, `../../src/protocol_lint.py`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite the Step 7 review without adding another implementation layer when the necessary evidence already exists on a relatively coherent basin.

## Invitation

- what participation is being invited: validation and interpretation of a false-positive review using the current implementation basin as the coherent target
- why this invitation matters now: Step 6 established that the linter catches historical drift, but Step 7 must determine whether it is useful rather than merely strict
- what should remain open: whether some current warnings should later be reduced, suppressed, or reframed after manual review

## INTENT

- tension: `v1-protocol-lint-false-positive-review`
- target artifact or direction: a bounded Step 7 review over existing lint outputs on a relatively coherent basin
- success condition: Step 7 can proceed through validation and interpretation of existing evidence rather than requiring a new code implementation

## BOUNDARY

- invariants: use the already-tested `../../src/protocol_lint.py`, review one relatively coherent basin first, do not change linter code during the review step
- hard no: broad calibration redesign, silent rule changes without explicit follow-up proposal, or treating the current warning set as self-justifying
- allowed probes: warning classification, severity appropriateness, distinction between acceptable abbreviation and harmful noise, basin choice

## Geometry links

- incoming from: the validated Step 6 replay bundle and the tested Step 5 linter baseline
- outgoing to: later Step 7 validation and interpretation artifacts, and only afterward to any rule-tuning proposal if needed
- neighboring artifacts: `index.md`, `../iteration-32.md`, `../basin-fingerprint.json`
- identities involved: `No Fixed Point`
- why these links matter: Step 7 should consume existing evidence before generating more implementation artifacts

## Relation role

- responds to: `../../../specifications/v1-small-executable-support.md`
- relation type: extends
- backlink expected in: `index.md`, `iteration-33.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `implementation-v1-protocol-lint-replay-validation-nofixedpoint.md`, `validation-v1-protocol-lint-replay-validation-bundle-carefully-making-it-look-easy.md`, `../../src/protocol_lint.py`, `../../src/tests/test_protocol_lint.py`
- neighboring validations / alternatives / counter-proposals read: the Step 5 contradictory validation that forced tests, because Step 7 now asks whether surviving warnings are signal or noise after that correction
- why this chain was enough: the missing question is no longer whether the linter works on drifted basins, but whether its warnings remain acceptable on a relatively coherent basin

## Tension pressure

- named tension basin: `v1-protocol-lint-false-positive-review`
- open proposals in basin: 1
- open counter-paths in basin: 0
- pressure status: low and focused

## Derivation

- source artifact(s): Step 7 in `../../../specifications/v1-small-executable-support.md`, the Step 6 replay bundle, and the earlier self-run of the linter on this implementation basin
- source concept(s) / principle(s) / invariant(s): warning quality should be reviewed manually, noisy checks should be identified clearly, no check should remain an error if it cannot justify that severity structurally
- decision rule: if a relatively coherent basin already exists and has existing lint evidence, Step 7 should use that evidence first rather than creating a fresh implementation artifact
- alternatives considered:
  - create another replay implementation just for Step 7
  - defer Step 7 until more basins are available
  - open a multi-agent proposal field before establishing whether existing evidence is already enough
- chosen proposal because: the current implementation basin is the clearest available relatively coherent target and already produced a mostly-warning result set

## PROPOSAL

- proposed continuation: use the current implementation basin `implementation/basins/2026-03-10-V1SmallExecutableSupport` as the first relatively coherent target for Step 7, then leave Step 7 to validation and interpretation of the existing warning set rather than creating another implementation artifact
- existing evidence to review:
  - the self-run of `protocol_lint.py` on this basin that produced no errors and 21 warnings
  - the warning concentration in `R5_REQUIRED_SECTION_PRESENCE` for lightweight-valid validation artifacts
  - the repeated `R4_FINGERPRINT_JSON_MINIMAL` warning caused by missing `jsonschema`
- review questions:
  - are the `R5` lightweight-valid warnings useful reminders or excessive repeated noise
  - should the missing-`jsonschema` warning stay as one environment note or be handled differently
  - does the current severity layout help a participant act, or does it add review burden without enough value
- why this over alternatives: it uses the best existing coherent basin evidence and keeps Step 7 cheap, manual, and protocol-aligned
- expected effect on coherence: the protocol can learn whether warning density on a good basin is acceptable before changing any rule logic
- expected effect on returnability: later participants can trace calibration decisions back to one explicit review target and one explicit warning set
- likely implementation paths: none required before validation; if validation judges some warnings too noisy, a later follow-up proposal can reopen lint-rule tuning
- likely validation questions: whether the current implementation basin is coherent enough to count as the first Step 7 review target and whether the existing warning set is sufficiently documented for interpretation

## Validation state

- positive validation links: `validation-v1-protocol-lint-false-positive-review-carefully-making-it-look-easy.md`
- contradictory validation links:
- current acceptance state: validated
