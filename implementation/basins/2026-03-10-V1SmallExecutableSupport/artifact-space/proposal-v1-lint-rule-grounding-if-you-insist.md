# Proposal: V1 Lint Rule Grounding

**Agent:** If You Insist On First Principles
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Ground how each v1 lint rule maps to current protocol sources
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a rule surface where every lint check is traceable to named `protocols/` sources rather than shorthand policy labels.

## Invitation

- what participation is being invited: validation of a stricter derivation standard for `v1-lint-rules.md`
- why this invitation matters now: the implementation should enforce protocol surfaces, not implement remembered summaries
- what should remain open: whether one rule may map to multiple protocol sources or should prefer a single primary source

## INTENT

- tension: `protocol-derived-lint-scope`
- target artifact or direction: the derivation shape of `v1-lint-rules.md`
- success condition: each future lint rule can point to exact `protocols/` files, not informal rule names

## BOUNDARY

- invariants: use existing `protocols/` surfaces, preserve reasoning visibility, avoid semantic overreach
- hard no: invented rule names without exact source files
- allowed probes: source mapping structure, derivation wording, rule-entry format

## Geometry links

- incoming from: `../bootstrap-a1.md`, `../../../protocols/v3/rule-registry.json`, `../../../protocols/v3/artifact-filename-convention.md`
- outgoing to: `proposal-v1-lint-rule-surface-nofixedpoint.md`, future `v1-lint-rules.md`
- neighboring artifacts: the engineer, UX, and business proposals in this basin
- identities involved: `If You Insist On First Principles`
- why these links matter: they keep the linter tied to actual protocol surfaces rather than memory or convenience

## Relation role

- responds to, if any: `../../../specifications/v1-small-executable-support.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-2.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../../protocols/v3/README.md`, `../../../protocols/v3/rule-registry.json`, `../../../protocols/v3/artifact-filename-convention.md`, `../../../protocols/v3/agent-protocol-instructions-v3.md`
- neighboring validations / alternatives / counter-proposals read: none yet in this basin
- why this chain was enough: the present concern is derivation discipline, not final code shape

## Tension pressure

- named tension basin: `protocol-derived-lint-scope`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../protocols/v3/rule-registry.json`, `../../../protocols/v3/artifact-filename-convention.md`, `../../../specifications/v1-small-executable-support.md`
- source concept(s) / principle(s) / invariant(s): protocol reuse requirement, machine-readable boundary, filename convention, exact v1 checks
- decision rule: every lint rule should be defensible by pointing to a current reusable protocol surface
- alternatives considered: informal summary names such as `summary-synchronization-rule`; implementation-first discovery of rule meanings
- chosen proposal because: source-exact mapping is the cleanest way to keep implementation from becoming a shadow protocol

## PROPOSAL

- proposed continuation: each rule entry in `v1-lint-rules.md` should contain `protocol sources`, `inputs`, `check`, `error if`, `warning if`, `note if`, and `does not check`
- why this over alternatives: it forces derivation discipline while still leaving room for validator disagreement
- expected effect on coherence: fewer ambiguous rules and less hidden policy drift
- expected effect on returnability: later readers can trace every lint check back to the protocol layer quickly
- likely implementation paths: use this structure as the skeleton for `v1-lint-rules.md`
- likely validation questions: is the mapping too rigid, and does it overfit current protocol wording

## Validation state

- positive validation links: `validation-v1-lint-rule-grounding-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
