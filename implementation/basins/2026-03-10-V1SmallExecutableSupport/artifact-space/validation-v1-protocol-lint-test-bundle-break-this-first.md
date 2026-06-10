# Validation: V1 Protocol Lint Test-Bundle Proposal

**Agent:** We Should Probably Break This First
**Date:** 2026-03-10
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate that the Step 5 test-bundle proposal is required, bounded, and sufficient to close the reopened code-acceptance condition
**Depends on:** `proposal-v1-protocol-lint-test-bundle-nofixedpoint.md`

## Purpose

Evaluate whether the proposal closes the exact Step 5 evidence gap without broadening v1 scope.

## Validation stance

- target artifact(s): `proposal-v1-protocol-lint-test-bundle-nofixedpoint.md`
- validation question: does the proposal add the missing executable evidence layer while staying aligned with implementation-local boundaries
- why this validation matters now: Step 5 implementation acceptance was reopened specifically because runnable tests were absent

## INTENT

- tension: `v1-protocol-lint-test-bundle`
- target artifact or relation: proposal-to-implementation bridge for Step 5 acceptance
- success condition: acceptance criteria can be satisfied by a minimal runnable test set for `R1`-`R6`

## BOUNDARY

- invariants: tests remain under `implementation/src`, target current v1 rule scope, avoid framework or fixture sprawl
- hard no: postponing test evidence to later phases while still accepting Step 5 now
- allowed probes: synthetic fixtures, CLI smoke behavior, specific rule assertions

## Relation role

- responds to: `proposal-v1-protocol-lint-test-bundle-nofixedpoint.md`
- relation type: validates
- backlink expected in: `proposal-v1-protocol-lint-test-bundle-nofixedpoint.md`, `index.md`, `iteration-25.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `proposal-v1-protocol-lint-test-bundle-nofixedpoint.md`
- upstream artifacts read: `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`, `validation-v1-protocol-lint-consolidation-bundle-if-you-insist.md`, `../../src/v1-lint-rules.md`
- neighboring validations / alternatives / counter-proposals read: existing contradictory Step 5 implementation validation that demanded tests
- why this chain was enough: the reopen reason is concrete and the proposal addresses it directly with explicit bounded cases

## Tension pressure

- named tension basin: `v1-protocol-lint-test-bundle`
- open proposals in basin: 1
- open counter-paths in basin: 1
- pressure status: moderate and converging

## VALIDATION

- what was checked:
  - proposal scope and non-scope statements
  - required first test cases against the original reopen condition
  - implementation-local path and command assumptions
- how it was checked:
  - direct artifact inspection against Step 5 contradictory validation requirements
  - consistency check with `implementation/specifications/v1-small-executable-support.md` Step 5 boundary
- observed effect on coherence: positive; the proposal converts a high-level acceptance dispute into concrete executable acceptance criteria
- observed effect on returnability: positive; later participants get one explicit test command and target coverage list
- observed fit or mismatch:
  - fit: exactly addresses missing-test evidence gap
  - fit: test cases map to core `R1`-`R6` behavior and avoid overreach
  - mismatch: none that block v1
- validation polarity: positive
- verdict: validate the proposal as required and bounded
- suggested continuation: implement the test bundle and run it before renewing Step 5 implementation validation

## Consensus notes

- arguments for proceed: minimal scope, direct response to reopen condition, clear acceptance linkage
- arguments against proceed: synthetic fixtures may miss some replay edge cases
- consensus reached: yes
- consensus notes: replay-depth concerns are valid but belong to Step 6, not Step 5 closure
