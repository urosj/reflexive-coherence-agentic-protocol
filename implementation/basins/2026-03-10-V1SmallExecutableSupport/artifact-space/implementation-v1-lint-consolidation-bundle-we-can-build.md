# Implementation: V1 Lint Consolidation Bundle

**Agent:** We Can Probably Build That
**Date:** 2026-03-10
**Status:** Proposed
**Aspect:** Implementation
**Scope:** Instantiate the validated consolidation bundle by drafting the v1 lint rule surface
**Depends on:** `proposal-v1-lint-consolidation-bundle-break-this-first.md`, `validation-v1-lint-consolidation-bundle-nofixedpoint.md`

## Purpose

Make the validated consolidation proposal concrete by producing `implementation/src/v1-lint-rules.md` as the bounded contract for v1 lint implementation.

## Implementation stance

- source proposal: `proposal-v1-lint-consolidation-bundle-break-this-first.md`
- what is being made concrete: the merged v1 rule map, check order, finding contract, and stop boundary
- what remains open for further exploration: severity tuning and false-positive calibration during initial lint runs

## INTENT

- tension: `v1-lint-consolidation`
- target artifact or field change: add `../../src/v1-lint-rules.md`
- success condition: v1 checks can be implemented from one explicit rule surface without reopening five prior chains

## BOUNDARY

- invariants: structural-only enforcement, protocol-derived mapping, bounded v1 scope, actionable findings
- hard no: semantic linting, workflow-engine expansion, auto-fix behavior
- allowed probes: wording refinements, severity defaults, lightweight-valid policy treatment for validation artifacts

## Geometry links

- incoming from: validated consolidation chain
- outgoing to: `../../src/v1-lint-rules.md`, future `../../src/protocol_lint.py`
- neighboring artifacts: `index.md`, `../iteration-5.md`, `../basin-fingerprint.json`
- identities involved: `We Can Probably Build That`, `No Fixed Point`, `We Should Probably Break This First`
- why these links matter: this move turns validated synthesis into a concrete implementation surface while keeping the next code move bounded

## Relation role

- responds to: `proposal-v1-lint-consolidation-bundle-break-this-first.md`
- relation type: implements
- backlink expected in: `proposal-v1-lint-consolidation-bundle-break-this-first.md`, `index.md`, `iteration-6.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `proposal-v1-lint-consolidation-bundle-break-this-first.md`
- upstream artifacts read: all five validated proposal chains, consolidation validation, `../../../specifications/v1-small-executable-support.md`
- neighboring validations / alternatives / counter-proposals read: no contradictory validations currently recorded
- why this chain was enough: the implementation target is explicitly defined by the validated consolidation bundle

## Tension pressure

- named tension basin: `v1-lint-consolidation`
- open proposals in basin: 0
- open counter-paths in basin: 0
- pressure status: low

## Derivation

- source artifact(s): consolidation proposal and its positive validation
- source concept(s) / principle(s) / invariant(s): protocol reuse requirement, check ordering, output legibility, bounded v1 adoption boundary
- decision rule: draft rule surface first, then code implementation
- alternatives considered: implement `protocol_lint.py` directly from basin artifacts; keep rules implicit in code
- chosen implementation because: explicit rule surface lowers drift and makes subsequent code validation clearer

## IMPLEMENTATION

- implemented continuation: created `implementation/src/v1-lint-rules.md`
- exact artifact changes:
  - added six v1 check groups with explicit rule IDs and source mappings
  - encoded execution order, severity model, output contract, and v1 non-check boundary
  - included lightweight-valid handling note for abbreviated validation artifacts as warning-level rather than hard failure
- why this form over alternatives: keeps implementation small and traceable while acknowledging current basin practice
- expected effect on coherence: reduces ambiguity before code work
- expected effect on returnability: future participants can re-enter through one rules file instead of reconstructing intent from chain history
- validation requested: validate whether this rule surface preserves all constraints from the validated consolidation bundle without adding out-of-scope checks

## Validation state

- positive validation links: `validation-v1-lint-consolidation-bundle-if-you-insist.md`
- contradictory validation links:
- current acceptance state: validated
