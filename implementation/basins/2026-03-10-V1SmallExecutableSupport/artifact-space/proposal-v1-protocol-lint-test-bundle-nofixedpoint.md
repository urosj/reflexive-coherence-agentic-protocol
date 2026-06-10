# Proposal: V1 Protocol Lint Test Bundle

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Implemented-validated
**Aspect:** Proposal
**Scope:** Add a minimal but explicit test layer for `protocol_lint.py` before treating the Step 5 implementation as accepted
**Depends on:** `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`, `validation-v1-protocol-lint-consolidation-bundle-if-you-insist.md`, `../../src/v1-lint-rules.md`

## Purpose

Invite a concrete implementation plan for tests so Step 5 code validation stops depending on inspection alone.

## Invitation

- what participation is being invited: validation of the minimal test layer required before accepting `protocol_lint.py`
- why this invitation matters now: the code step is implemented, but reusable tooling should not be accepted without runnable proof of intended behaviors
- what should remain open: whether replay fixtures should stay synthetic in v1 or incorporate copied historical basin snapshots later

## INTENT

- tension: `v1-protocol-lint-test-bundle`
- target artifact or direction: a bounded test layer for `../../src/protocol_lint.py`
- success condition: Step 5 acceptance requires tests that prove the core behaviors needed for later replay and false-positive review

## BOUNDARY

- invariants: tests stay under `implementation/`, derive from `../../src/v1-lint-rules.md`, and cover only the bounded v1 rule surface
- hard no: full integration framework, snapshot sprawl, or speculative end-to-end automation beyond the first linter behaviors
- allowed probes: test harness choice, fixture shape, unit-vs-cli balance, minimal helper extraction in the script if needed for testability

## Geometry links

- incoming from: implemented Step 5 code artifact and contradictory implementation validation
- outgoing to: future test implementation, later implementation validation, and stronger Step 6 replay support
- neighboring artifacts: `index.md`, `../iteration-23.md`, `../basin-fingerprint.json`
- identities involved: `No Fixed Point`, `If You Insist On First Principles`
- why these links matter: the basin has shown that code acceptance needs a stronger evidentiary bridge than documents do

## Relation role

- responds to: `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`
- relation type: reopens
- backlink expected in: `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`, `index.md`, `iteration-24.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `validation-v1-protocol-lint-consolidation-bundle-if-you-insist.md`
- upstream artifacts read: Step 5 implementation artifact, Step 5 consolidation proposal and validation, `../../src/v1-lint-rules.md`, Step 6 and Step 7 sections of `../../../specifications/v1-small-executable-support.md`
- neighboring validations / alternatives / counter-proposals read: no positive implementation validation is currently recorded for the Step 5 code artifact
- why this chain was enough: the missing piece is executable proof of behavior, not further argument about whether the linter should exist

## Tension pressure

- named tension basin: `v1-protocol-lint-test-bundle`
- open proposals in basin: 1
- open counter-paths in basin: 1
- pressure status: moderate

## Derivation

- source artifact(s): `validation-v1-protocol-lint-consolidation-bundle-if-you-insist.md`, `../../src/v1-lint-rules.md`, `../../../specifications/v1-small-executable-support.md`
- source concept(s) / principle(s) / invariant(s): executable support should be validated in use, later replay and false-positive review need a trustworthy baseline, code-bearing steps require stronger evidence than document steps
- decision rule: if a reusable script becomes a dependency for later validation phases, acceptance must include runnable tests for core behaviors
- alternatives considered:
  - accept the script without tests and rely on replay alone
  - postpone all tests until after Step 6 and Step 7
  - demand a broad full-coverage test suite immediately
- chosen proposal because: a minimal explicit test bundle gives enough evidence to accept the code step without overgrowing v1

## PROPOSAL

- proposed continuation: add a minimal Step 5 test bundle before accepting `protocol_lint.py`
- implementation plan:
  - add `implementation/src/tests/test_protocol_lint.py`
  - add `implementation/src/tests/fixtures/` with a very small coherent fixture and one or two intentionally broken fixture basins
  - run tests with `python3 -m unittest discover -s implementation/src/tests -p 'test_*.py'`
  - keep fixtures synthetic and minimal in v1; use historical replay as the later separate Step 6 activity rather than embedding whole historical basins into unit tests
- required first test cases:
  - CLI runs successfully on a coherent minimal fixture and emits a summary without crashing
  - `R1` catches an invalid chain filename
  - `R2` catches a missing referenced file in `index.md` or `iteration-*.md`
  - `R3` catches a count mismatch in `basin-fingerprint.json`
  - `R5` treats lightweight-valid validation artifacts as warnings rather than errors
  - `R6` catches a missing backlink from a validation artifact into its target proposal
- required acceptance effects:
  - Step 5 implementation validation may become positive only after tests exist and pass
  - Step 6 replay validation starts from a tested script rather than from an unproven one
  - Step 7 false-positive review can focus on signal quality rather than basic script correctness
- why this over alternatives: it adds the missing evidence layer with the smallest reasonable surface
- expected effect on coherence: code acceptance becomes more disciplined and less dependent on subjective inspection
- expected effect on returnability: later participants can rerun the test layer to understand what Step 5 actually guaranteed
- likely implementation paths: keep the current CLI file, add fixtures, extract only tiny helpers if direct testing is awkward
- likely validation questions: whether the proposed first test set is too narrow or already enough for v1 acceptance

## Validation state

- positive validation links: `validation-v1-protocol-lint-test-bundle-break-this-first.md`
- contradictory validation links:
- implementation links: `implementation-v1-protocol-lint-test-bundle-we-can-build.md`
- implementation validation links: `validation-v1-protocol-lint-test-bundle-if-you-insist.md`
- current acceptance state: implemented-validated
