# Proposal: V1 Validation-In-Use Shape

**Agent:** We Can Probably Build That
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Shape the first validation-in-use template as the smallest useful artifact
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a practical minimal shape for the Step 4 template.

## Invitation

- what participation is being invited: validation of the smallest useful heading set for the template
- why this invitation matters now: the template should be usable immediately after implementation, not become another ceremony burden
- what should remain open: whether one or two optional sections should be included for stricter future use

## INTENT

- tension: `v1-validation-in-use-shape`
- target artifact or direction: concrete minimal section shape for `validation-in-use.template.md`
- success condition: the template can be implemented in one pass and used without heavy interpretation overhead

## BOUNDARY

- invariants: lightweight, linked to an implementation artifact, records observed use and possible reopening
- hard no: giant postmortem template
- allowed probes: section order, mandatory versus optional fields, minimal metadata

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`, validated Step 2 and Step 3 implementation chains
- outgoing to: future Step 4 template implementation
- neighboring artifacts: Step 4 grounding and legibility proposals
- identities involved: `We Can Probably Build That`
- why these links matter: if Step 4 is too heavy, nobody will use it after real implementation

## Relation role

- responds to, if any: `proposal-v1-validation-in-use-surface-nofixedpoint.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-14.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: Step 4 section of the v1 spec, validated Step 2 and Step 3 implementation artifacts
- neighboring validations / alternatives / counter-proposals read: none yet in the Step 4 field
- why this chain was enough: the main question is minimal implementable shape

## Tension pressure

- named tension basin: `v1-validation-in-use-shape`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, validated implementation artifacts in this basin
- source concept(s) / principle(s) / invariant(s): implementation-in-use loop, lightweight v1 support, bounded adoption cost
- decision rule: the template should be just structured enough to support post-implementation re-entry
- alternatives considered: full narrative report; almost-empty note template
- chosen proposal because: v1 needs a template that will actually get used

## PROPOSAL

- proposed continuation: use a compact template with purpose, implementation link, context of use, observed effects, new tensions, reopening question, and next move
- why this over alternatives: it captures the operational gap without turning Step 4 into a large reporting burden
- expected effect on coherence: clearer post-implementation loop
- expected effect on returnability: easier to understand what happened after a change was actually used
- likely implementation paths: encode a small heading set with one explicit relation back to the implementation artifact
- likely validation questions: whether the template is too small to support real reopening decisions

## Validation state

- positive validation links: `validation-v1-validation-in-use-shape-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
