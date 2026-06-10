# Implementation: V1 Protocol Lint Replay Validation

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Implemented
**Aspect:** Implementation
**Scope:** Instantiate the first bounded Step 6 replay pass for the tested `protocol_lint.py`
**Depends on:** `proposal-v1-protocol-lint-replay-validation-nofixedpoint.md`, `../../src/protocol_lint.py`

## Purpose

Make the Step 6 replay proposal concrete by running the linter against two historically drifted basins and recording the outputs under this implementation basin.

## Implementation stance

- source proposal: `proposal-v1-protocol-lint-replay-validation-nofixedpoint.md`
- what is being made concrete: one replay bundle consisting of raw JSON outputs, raw text outputs, and a short classification summary
- what remains open for further exploration: whether replay findings should change lint severities or reveal additional rule gaps after validation

## INTENT

- tension: `v1-protocol-lint-replay-validation`
- target artifact or field change: add replay outputs under `../replay/` and record what they imply for Step 6
- success condition: Step 6 leaves actual replay evidence against known drift basins, not just a plan to replay later

## BOUNDARY

- invariants: use the existing `protocol_lint.py` without patching it during replay, keep replay targets historical, keep outputs local to this implementation basin
- hard no: editing replay target basins as part of replay, suppressing noisy findings, or treating replay as validation by itself
- allowed probes: target basin choice, output capture format, concise classification of findings and escapes

## Geometry links

- incoming from: the tested Step 5 linter baseline and the Step 6 replay proposal
- outgoing to: `../replay/protocol-context-engine-probe.findings.json`, `../replay/protocol-context-engine-probe.findings.txt`, `../replay/exploration-protocol.findings.json`, `../replay/exploration-protocol.findings.txt`, and later Step 6 validation
- neighboring artifacts: `index.md`, `../iteration-30.md`, `../basin-fingerprint.json`
- identities involved: `No Fixed Point`
- why these links matter: the replay evidence should be inspectable as raw outputs, not only as an interpretation

## Relation role

- responds to: `proposal-v1-protocol-lint-replay-validation-nofixedpoint.md`
- relation type: implements
- backlink expected in: `proposal-v1-protocol-lint-replay-validation-nofixedpoint.md`, `index.md`, `iteration-31.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `proposal-v1-protocol-lint-replay-validation-nofixedpoint.md`
- upstream artifacts read: `../../src/protocol_lint.py`, `../../src/tests/test_protocol_lint.py`, `../../../specifications/v1-small-executable-support.md`, `interpretation-step-5-test-closure-nofixedpoint.md`
- neighboring validations / alternatives / counter-proposals read: no Step 6 validation exists yet; this is the first replay implementation pass
- why this chain was enough: the code baseline is already tested and the replay target set is intentionally small

## Tension pressure

- named tension basin: `v1-protocol-lint-replay-validation`
- open proposals in basin: 0
- open counter-paths in basin: 0
- pressure status: low

## Derivation

- source artifact(s): the Step 6 replay proposal and the tested Step 5 linter
- source concept(s) / principle(s) / invariant(s): empirical replay, bounded historical targets, raw evidence preservation, no silent repair
- decision rule: implement replay as raw evidence capture plus concise classification, leaving judgment to later validation
- alternatives considered:
  - replay only one basin
  - replay a larger set of basins immediately
  - skip raw text outputs and keep only JSON
- chosen implementation because: two replay targets are enough to exercise multiple rule groups while remaining small, and paired text/JSON outputs support both human and machine re-entry

## IMPLEMENTATION

- implemented continuation: ran `../../src/protocol_lint.py` against two historical basins and stored the outputs under `../replay/`
- exact artifact changes:
  - added `replay/protocol-context-engine-probe.findings.json`
  - added `replay/protocol-context-engine-probe.findings.txt`
  - added `replay/exploration-protocol.findings.json`
  - added `replay/exploration-protocol.findings.txt`
- executed commands:
  - `python3 implementation/src/protocol_lint.py experiments/2026-03-10-ProtocolContextEngineProbe --json-output implementation/basins/2026-03-10-V1SmallExecutableSupport/replay/protocol-context-engine-probe.findings.json`
  - `python3 implementation/src/protocol_lint.py experiments/2026-03-10-ExplorationProtocol --json-output implementation/basins/2026-03-10-V1SmallExecutableSupport/replay/exploration-protocol.findings.json`
- replay summary:
  - `ProtocolContextEngineProbe`: 13 findings total (`9` errors, `4` warnings); rule distribution: `R1=5`, `R2=3`, `R3=1`, `R4=1`, `R6=3`
  - `ExplorationProtocol`: 21 findings total (`11` errors, `10` warnings); rule distribution: `R1=8`, `R3=5`, `R4=3`, `R6=5`
- caught historical drift:
  - nonconforming artifact filenames and legacy naming patterns
  - broken neighboring-surface references
  - fingerprint count drift and missing `iterations_run`
  - missing validation backlinks in proposals
- unexpected noise or escape notes:
  - `jsonschema` missing appears as a repeated environment warning across replay targets rather than a basin-local drift signal
  - some `R1` findings are legacy convention mismatches rather than current live drift, so validation should distinguish historical nonconformance from bad current advice
  - authorship ownership misuse is still not modeled by the linter; replay does not catch one agent pretending to be another participant
- replay evidence matrix:
  - `ProtocolContextEngineProbe`:
    - true-positive candidates: broken neighbor references (`R2`), fingerprint mismatch (`R3`), missing proposal backlinks (`R6`)
    - context-sensitive warnings: nested validation subject-slugs under `R1`
  - `ExplorationProtocol`:
    - true-positive candidates: invalid filename prefix (`R1`), fingerprint drift and missing `iterations_run` (`R3`), missing proposal backlinks (`R6`)
    - context-sensitive warnings: nested validation subject-slugs (`R1`) and missing optional fingerprint keys (`R4`)
- why this form over alternatives: it leaves raw evidence behind and keeps the classification summary small enough to validate later
- expected effect on coherence: Step 6 now has empirical replay evidence rather than only a tested linter in isolation
- expected effect on returnability: later validators can inspect the raw outputs, rerun the same commands, and compare rule-group coverage against the historical drift patterns
- external validation requested: validate whether the replay results count as true positives often enough to satisfy Step 6 and whether the recorded noise should reopen lint-rule tuning

## Validation state

- positive validation links: `validation-v1-protocol-lint-replay-validation-bundle-carefully-making-it-look-easy.md`
- contradictory validation links:
- current acceptance state: validated
