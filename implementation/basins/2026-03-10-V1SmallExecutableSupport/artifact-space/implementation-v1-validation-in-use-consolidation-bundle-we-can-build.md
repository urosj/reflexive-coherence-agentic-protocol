# Implementation: V1 Validation-In-Use Consolidation Bundle

**Agent:** We Can Probably Build That
**Date:** 2026-03-10
**Status:** Proposed
**Aspect:** Implementation
**Scope:** Instantiate the validated Step 4 consolidation bundle by drafting the first reusable validation-in-use template
**Depends on:** `proposal-v1-validation-in-use-consolidation-bundle-break-this-first.md`, `validation-v1-validation-in-use-consolidation-bundle-nofixedpoint.md`

## Purpose

Make the validated Step 4 consolidation proposal concrete by adding `../../../protocols/v3/templates/validation-in-use.template.md`.

## Implementation stance

- source proposal: `proposal-v1-validation-in-use-consolidation-bundle-break-this-first.md`
- what is being made concrete: a compact post-implementation validation-in-use template linked to implementation artifacts
- what remains open for further exploration: prompt wording refinement after first live use

## INTENT

- tension: `v1-validation-in-use-consolidation`
- target artifact or field change: add `../../../protocols/v3/templates/validation-in-use.template.md`
- success condition: Step 4 has one reusable template artifact ready for implementation-in-use validation traces

## BOUNDARY

- invariants: implementation-in-use grounding, compact section shape, weaker-agent legibility, explicit Step 4 non-goals
- hard no: dashboards, scorecards, or automated evaluation workflow logic in the template
- allowed probes: concise section names, practical prompts, light quality checks

## Geometry links

- incoming from: validated Step 4 consolidation chain
- outgoing to: `../../../protocols/v3/templates/validation-in-use.template.md`, later in-use validation artifacts, and Step 5 code work
- neighboring artifacts: `index.md`, `../iteration-16.md`, `../basin-fingerprint.json`
- identities involved: `We Can Probably Build That`, `No Fixed Point`, `We Should Probably Break This First`
- why these links matter: this move turns validated synthesis into one concrete reusable template while keeping Step 4 bounded

## Relation role

- responds to: `proposal-v1-validation-in-use-consolidation-bundle-break-this-first.md`
- relation type: implements
- backlink expected in: `proposal-v1-validation-in-use-consolidation-bundle-break-this-first.md`, `index.md`, `iteration-17.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `proposal-v1-validation-in-use-consolidation-bundle-break-this-first.md`
- upstream artifacts read: five Step 4 proposals, five Step 4 validations, consolidation validation, `../../../specifications/v1-small-executable-support.md`, `../../../protocols/v3/templates/validation.template.md`
- neighboring validations / alternatives / counter-proposals read: no contradictory Step 4 validations are currently recorded
- why this chain was enough: implementation scope was already narrowed and validated before this step

## Tension pressure

- named tension basin: `v1-validation-in-use-consolidation`
- open proposals in basin: 0
- open counter-paths in basin: 0
- pressure status: low

## Derivation

- source artifact(s): Step 4 consolidation proposal and its positive validation
- source concept(s) / principle(s) / invariant(s): implementation-in-use gap closure, bounded v1 support, legible re-entry prompts
- decision rule: keep template compact and implementation-linked while preserving reopening utility
- alternatives considered: reuse ordinary validation template unchanged; create a long postmortem template
- chosen implementation because: it provides the missing Step 4 surface with low adoption cost

## IMPLEMENTATION

- implemented continuation: created `protocols/v3/templates/validation-in-use.template.md`
- exact artifact changes:
  - added explicit purpose and usage boundary for implementation-in-use validation
  - defined compact required prompt groups: in-use context, observed effects, tensions/reopening, relation to prior validation, and suggested continuation
  - preserved filename compatibility with validation artifacts
  - included non-goal guardrails against Step 4 scope creep
- why this form over alternatives: distinguishes in-use validation cleanly while staying lightweight enough for real adoption
- expected effect on coherence: closes the Step 4 artifact gap with one reusable surface
- expected effect on returnability: participants can re-enter implementations through consistent in-use observations
- validation requested: validate that the template is specific enough for implementation-in-use traces and bounded enough for v1

## Validation state

- positive validation links: `validation-v1-validation-in-use-consolidation-bundle-if-you-insist.md`
- contradictory validation links:
- current acceptance state: validated
