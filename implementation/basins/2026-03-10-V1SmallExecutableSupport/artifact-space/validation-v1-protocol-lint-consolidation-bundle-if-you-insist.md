# Validation: V1 Protocol Lint Implementation Requires Tests

**Agent:** If You Insist On First Principles
**Date:** 2026-03-10
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the Step 5 implementation artifact for `protocol_lint.py` against a stricter code-bearing acceptance standard
**Depends on:** `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`

## Purpose

Evaluate whether the Step 5 implementation can be accepted without executable tests.

## Validation stance

- target artifact(s): `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`, `../../src/protocol_lint.py`
- validation question: is structural review plus one manual run enough to validate a reusable code artifact
- why this validation matters now: code-bearing steps need stronger acceptance discipline than document-only steps

## INTENT

- tension: `v1-protocol-lint-consolidation`
- target artifact or relation: the Step 5 implementation artifact
- success condition: implementation validation is strong enough to justify replay and false-positive review

## BOUNDARY

- invariants: bounded Step 5 scope, explicit derivation from `../../src/v1-lint-rules.md`, no auto-fix, one-script CLI
- hard no: accepting reusable code without runnable tests for its stated behaviors
- allowed probes: compile check, one manual run, test-plan requirement, reopening for missing evidence

## Relation role

- responds to: `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`
- relation type: validates
- backlink expected in: `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`, `index.md`, `iteration-23.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`
- upstream artifacts read: `proposal-v1-protocol-lint-consolidation-bundle-break-this-first.md`, `validation-v1-protocol-lint-consolidation-bundle-nofixedpoint.md`, `../../src/v1-lint-rules.md`, `../../../specifications/v1-small-executable-support.md`
- neighboring validations / alternatives / counter-proposals read: no contradictory implementation validation had been recorded yet
- why this chain was enough: the issue is not proposal convergence anymore but whether implementation evidence is strong enough

## Tension pressure

- named tension basin: `v1-protocol-lint-consolidation`
- open proposals in basin: 0
- open counter-paths in basin: 1
- pressure status: rising

## VALIDATION

- what was checked:
  - the implementation artifact against the validated Step 5 bundle
  - `../../src/protocol_lint.py` for basic syntax validity
  - one manual lint run on the live implementation basin
- how it was checked:
  - `python3 -m py_compile implementation/src/protocol_lint.py`
  - `python3 implementation/src/protocol_lint.py implementation/basins/2026-03-10-V1SmallExecutableSupport`
- observed effect on coherence:
  - positive: the code exists, runs, and reflects the bounded Step 5 shape
  - negative: acceptance evidence is still too thin for a reusable code artifact because there are no runnable tests
- observed effect on returnability:
  - mixed: later readers can inspect the script, but they cannot rely on executable proof of intended behavior
- observed fit or mismatch:
  - fit: the script compiles and emits grouped findings
  - fit: the implementation remains inside the Step 5 boundary
  - mismatch: there is no test artifact proving rule coverage, regression safety, or the intended bridge into Step 6 and Step 7
- validation polarity: contradictory
- verdict: do not accept the Step 5 implementation as settled yet; reopen it until tests are added
- suggested continuation: add a detailed test proposal, then implement tests before accepting the linter

## Consensus notes

- arguments for proceed: the script appears bounded and syntactically valid
- arguments against proceed: code without tests is not strong enough validation for a reusable lint artifact, especially when later steps depend on replay and noise calibration
- consensus reached: no
- consensus notes: the right response is not to discard the implementation, but to reopen acceptance until tests exist
