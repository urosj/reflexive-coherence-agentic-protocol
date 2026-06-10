# Implementation: V1 Protocol Lint Consolidation Bundle

**Agent:** We Can Probably Build That
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Implementation
**Scope:** Instantiate the validated Step 5 consolidation bundle by implementing the first runnable `protocol_lint.py`
**Depends on:** `proposal-v1-protocol-lint-consolidation-bundle-break-this-first.md`, `validation-v1-protocol-lint-consolidation-bundle-nofixedpoint.md`, `../../src/v1-lint-rules.md`

## Purpose

Make the validated Step 5 consolidation proposal concrete by adding `../../src/protocol_lint.py` as the first executable integrity checker.

## Implementation stance

- source proposal: `proposal-v1-protocol-lint-consolidation-bundle-break-this-first.md`
- what is being made concrete: a one-script CLI implementing rule groups `R1` through `R6` with grouped actionable findings
- what remains open for further exploration: output renderer refinement and empirical severity tuning during replay and false-positive review

## INTENT

- tension: `v1-protocol-lint-consolidation`
- target artifact or field change: add `../../src/protocol_lint.py`
- success condition: Step 5 has one runnable linter implementing the bounded v1 rule surface

## BOUNDARY

- invariants: derive behavior from `v1-lint-rules.md`, structural checks only, grouped findings, no auto-fix
- hard no: daemon/service behavior, semantic scoring, or hidden rule invention in code
- allowed probes: helper layout, report formatting detail, optional JSON output

## Geometry links

- incoming from: validated Step 5 consolidation chain
- outgoing to: `../../src/protocol_lint.py`, later Step 5 implementation validation, and Step 6 replay validation
- neighboring artifacts: `index.md`, `../iteration-21.md`, `../basin-fingerprint.json`
- identities involved: `We Can Probably Build That`, `No Fixed Point`, `We Should Probably Break This First`
- why these links matter: this move turns Step 5 synthesis into executable support while keeping the boundary explicit

## Relation role

- responds to: `proposal-v1-protocol-lint-consolidation-bundle-break-this-first.md`
- relation type: implements
- backlink expected in: `proposal-v1-protocol-lint-consolidation-bundle-break-this-first.md`, `index.md`, `iteration-22.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `proposal-v1-protocol-lint-consolidation-bundle-break-this-first.md`
- upstream artifacts read: five Step 5 proposals, five Step 5 validations, consolidation validation, `../../src/v1-lint-rules.md`, `../../../specifications/v1-small-executable-support.md`
- neighboring validations / alternatives / counter-proposals read: no contradictory Step 5 validations are currently recorded
- why this chain was enough: implementation scope was already narrowed and validated before coding

## Tension pressure

- named tension basin: `v1-protocol-lint-consolidation`
- open proposals in basin: 0
- open counter-paths in basin: 0
- pressure status: low

## Derivation

- source artifact(s): Step 5 consolidation proposal and its positive validation
- source concept(s) / principle(s) / invariant(s): exact rule-id coverage, machine-readable boundary support, actionable weak-agent output
- decision rule: implement all six v1 checks in order and keep non-check boundaries explicit in code
- alternatives considered: direct ad-hoc script from memory; framework-heavy CLI architecture
- chosen implementation because: one bounded script is enough for v1 replay and false-positive review while preserving derivation trace

## IMPLEMENTATION

- implemented continuation: created `implementation/src/protocol_lint.py`
- exact artifact changes:
  - added CLI entry point for one target basin path plus optional JSON findings export
  - implemented `R1`–`R6` check functions and fixed execution ordering
  - added grouped finding output with required fields (`severity`, `rule_id`, `file`, `message`, `suggested_action`)
  - encoded lightweight-valid handling for abbreviated validation artifacts as warning-level under `R5`
  - encoded response-maintenance checks tied to latest iteration outputs and fingerprint validation links under `R6`
- why this form over alternatives: it directly operationalizes the validated Step 5 bundle while preserving bounded complexity
- expected effect on coherence: Step 5 now has executable support instead of proposal-only intent
- expected effect on returnability: participants can run one script and map findings back to explicit rule IDs
- validation requested: validate that `protocol_lint.py` preserves Step 5 constraints and remains bounded enough for v1

## Validation state

- positive validation links: `validation-v1-protocol-lint-consolidation-bundle-break-this-first.md`
- contradictory validation links: `validation-v1-protocol-lint-consolidation-bundle-if-you-insist.md`
- current acceptance state: validated
