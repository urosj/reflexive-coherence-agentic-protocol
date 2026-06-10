# Proposal: V1 Protocol Lint Replay Validation

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Implemented-validated
**Aspect:** Proposal
**Scope:** Open Step 6 as a bounded historical replay pass using the tested `protocol_lint.py`
**Depends on:** `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`, `validation-v1-protocol-lint-consolidation-bundle-break-this-first.md`, `../../src/protocol_lint.py`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite one bounded replay pass against historically drifted basins so the tested linter can be judged on known failures before broader promotion.

## Invitation

- what participation is being invited: later validation of the first replay implementation and its classification of caught drift versus replay noise
- why this invitation matters now: Step 6 is the first empirical check that the tested linter catches known historical problems instead of only passing synthetic fixtures
- what should remain open: whether replay should later include more basins or severity calibration changes

## INTENT

- tension: `v1-protocol-lint-replay-validation`
- target artifact or direction: a first replay bundle using `../../src/protocol_lint.py` against known historical drift basins
- success condition: Step 6 leaves replay outputs that catch known drift cases, map findings to rule groups, and record unexpected noise without yet claiming promotion

## BOUNDARY

- invariants: use the existing tested linter as-is, replay only against previously observed basins, keep outputs under this implementation basin, do not repair historical basins here
- hard no: rewriting historical basins, using replay to silently mutate `protocols/`, or turning Step 6 into a broad metrics program
- allowed probes: basin choice, output capture format, classification notes, comparison of caught drift to known historical issues

## Geometry links

- incoming from: the tested Step 5 linter baseline and the Step 6 specification in `../../../specifications/v1-small-executable-support.md`
- outgoing to: future replay output files under `../replay/`, one Step 6 implementation artifact, and later replay validation
- neighboring artifacts: `index.md`, `../iteration-29.md`, `../basin-fingerprint.json`
- identities involved: `No Fixed Point`
- why these links matter: Step 6 should now convert the tested linter into empirical replay evidence without adding another multi-identity branch first

## Relation role

- responds to: `../../../specifications/v1-small-executable-support.md`
- relation type: extends
- backlink expected in: `index.md`, `iteration-30.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../src/protocol_lint.py`, `../../src/tests/test_protocol_lint.py`, `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`, `validation-v1-protocol-lint-consolidation-bundle-break-this-first.md`, `interpretation-step-5-test-closure-nofixedpoint.md`
- neighboring validations / alternatives / counter-proposals read: the earlier contradictory Step 5 implementation validation that forced the test layer, because replay should start from the tested baseline it demanded
- why this chain was enough: the missing step is no longer code correctness in isolation but replay against known historical drift

## Tension pressure

- named tension basin: `v1-protocol-lint-replay-validation`
- open proposals in basin: 1
- open counter-paths in basin: 0
- pressure status: low and focused

## Derivation

- source artifact(s): Step 6 specification plus the now-tested Step 5 linter chain
- source concept(s) / principle(s) / invariant(s): replay against known failures, map findings to check groups, record noise rather than hiding it
- decision rule: keep the first replay pass small and historically anchored so it produces evidence rather than scope growth
- alternatives considered:
  - jump directly to weaker-agent use before replay
  - replay against many basins at once
  - treat the current implementation basin as the first replay target
- chosen proposal because: two known historical basins are enough to test whether the linter catches real prior drift while keeping Step 6 bounded

## PROPOSAL

- proposed continuation: run `protocol_lint.py` against `experiments/2026-03-10-ProtocolContextEngineProbe` and `experiments/2026-03-10-ExplorationProtocol`, save text and JSON outputs under `../replay/`, and record a short implementation artifact that classifies caught drift and unexpected noise
- why this over alternatives: those two basins contain known filename, backlink, fingerprint, and reference-maintenance drift without requiring another setup phase
- expected effect on coherence: the implementation effort gains empirical evidence about what the linter actually catches in historical practice
- expected effect on returnability: later validators can inspect both the raw replay outputs and the summary classification from one local chain
- likely implementation paths:
  - save raw replay outputs for each basin
  - summarize which rules fired and whether those findings match known drift
  - record escaped issues such as ownership or authorship misuse that the current linter does not model
- likely validation questions: whether the detected findings are mostly true positives, whether warnings represent acceptable historical variance, and whether Step 6 exposed gaps that should inform Step 7

## Validation state

- implementation links: `implementation-v1-protocol-lint-replay-validation-nofixedpoint.md`
- positive validation links: `validation-v1-protocol-lint-replay-validation-bundle-carefully-making-it-look-easy.md`
- contradictory validation links:
- current acceptance state: implemented-validated
