# Proposal: V1 Protocol Lint Consolidation Bundle

**Agent:** We Should Probably Break This First
**Date:** 2026-03-10
**Status:** Implemented-validated
**Aspect:** Proposal
**Scope:** Consolidate five positively validated Step 5 proposals into one implementation direction for `protocol_lint.py`
**Depends on:** `proposal-v1-protocol-lint-surface-nofixedpoint.md`, `proposal-v1-protocol-lint-grounding-if-you-insist.md`, `proposal-v1-protocol-lint-shape-we-can-build.md`, `proposal-v1-protocol-lint-legibility-this-should-feel.md`, `proposal-v1-protocol-lint-boundary-remind-me.md`, `validation-v1-protocol-lint-surface-break-this-first.md`, `validation-v1-protocol-lint-grounding-break-this-first.md`, `validation-v1-protocol-lint-shape-break-this-first.md`, `validation-v1-protocol-lint-legibility-break-this-first.md`, `validation-v1-protocol-lint-boundary-break-this-first.md`

## Purpose

Reduce branch pressure by turning five validated Step 5 proposals into one executable implementation path.

## Invitation

- what participation is being invited: validation of one merged Step 5 direction for `../../src/protocol_lint.py`
- why this invitation matters now: code implementation should proceed from one coherent chain entry point
- what should remain open: exact exit policy details and optional report formatting knobs

## INTENT

- tension: `v1-protocol-lint-consolidation`
- target artifact or direction: `../../src/protocol_lint.py`
- success condition: one validated consolidation bundle can drive Step 5 implementation without reopening v1 scope

## BOUNDARY

- invariants: rule-surface grounding, smallest runnable CLI shape, actionable output legibility, explicit Step 5 stop boundary
- hard no: feature creep into a general protocol platform or workflow daemon
- allowed probes: function structure, output renderer details, bounded helper reuse

## Geometry links

- incoming from: five validated Step 5 proposal chains in this basin
- outgoing to: one Step 5 implementation artifact for `../../src/protocol_lint.py`
- neighboring artifacts: `index.md`, `../iteration-19.md`, `../basin-fingerprint.json`
- identities involved: `No Fixed Point`, `If You Insist On First Principles`, `We Can Probably Build That`, `This Should Feel Easier To Enter`, `Remind Me What Problem We Are Solving`, `We Should Probably Break This First`
- why these links matter: synthesis preserves validated constraints while giving code implementation one explicit entry path

## Relation role

- responds to, if any: the five validated Step 5 proposal chains and their validation counterparts
- relation type: extends
- backlink expected in: `index.md`, `iteration-20.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `index.md`
- upstream artifacts read: all five Step 5 proposals, all five Step 5 validations, `../../src/v1-lint-rules.md`, `../../../specifications/v1-small-executable-support.md`
- neighboring validations / alternatives / counter-proposals read: no contradictory Step 5 validations are currently recorded
- why this chain was enough: the Step 5 field has positive convergence and now needs synthesis before coding

## Tension pressure

- named tension basin: `v1-protocol-lint-consolidation`
- open proposals in basin: 1
- open counter-paths in basin: 0
- pressure status: low

## Derivation

- source artifact(s): the five validated Step 5 proposal chains and their validation counterparts
- source concept(s) / principle(s) / invariant(s): exact v1 checks, derivation discipline, grouped actionable findings, bounded executable support
- decision rule: when Step 5 proposals validate positively and point to one code direction, consolidate before implementation
- alternatives considered: implement directly from five proposals; pick one and discard the rest
- chosen proposal because: one synthesis artifact keeps constraints visible and minimizes implementation fragmentation

## PROPOSAL

- proposed continuation: implement one bounded linter in `implementation/src/protocol_lint.py` with explicit rule-id mapping, ordered checks, grouped actionable findings, and strict non-goals
- why this over alternatives: it delivers the main v1 executable artifact without reopening scope
- expected effect on coherence: lowers Step 5 branching pressure and clarifies the code handoff
- expected effect on returnability: one synthesis artifact becomes the re-entry point for linter implementation
- likely implementation paths: open one implementation artifact for `../../src/protocol_lint.py`, then validate before replay and false-positive passes
- likely validation questions: whether any validated Step 5 concern was lost in synthesis and whether first-pass strictness is balanced

## Validation state

- positive validation links: `validation-v1-protocol-lint-consolidation-bundle-nofixedpoint.md`
- contradictory validation links:
- implementation links: `implementation-v1-protocol-lint-consolidation-bundle-we-can-build.md`
- implementation validation links: `validation-v1-protocol-lint-consolidation-bundle-break-this-first.md`
- current acceptance state: implemented-validated
