# Proposal: V1 Lint Rule Surface

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** First local proposal for the v1 lint-rule surface
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a coherent first local shape for `v1-lint-rules.md` before implementation code exists.

## Invitation

- what participation is being invited: validation of the proposed rule-surface structure before coding begins
- why this invitation matters now: v1 should not let the linter invent policy ad hoc
- what should remain open: exact severity calibration and which checks belong in v1 versus later phases

## INTENT

- tension: `protocol-derived-lint-scope`
- target artifact or direction: `implementation/src/v1-lint-rules.md`
- success condition: a validator can confirm the first rule surface is concrete enough to implement from directly

## BOUNDARY

- invariants: derive from `protocols/`, stay structural, stay local to implementation
- hard no: no semantic coherence scoring and no protocol redesign through lint rules
- allowed probes: rule wording, severity shape, mapping shape, check ordering

## Geometry links

- incoming from: `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`
- outgoing to: future `v1-lint-rules.md`, later implementation of `../../src/protocol_lint.py`
- neighboring artifacts: the four identity-specific proposals opened in this same step
- identities involved: `No Fixed Point`, `If You Insist On First Principles`, `We Can Probably Build That`, `This Should Feel Easier To Enter`, `Remind Me What Problem We Are Solving`
- why these links matter: the synthesis proposal gives agent three one local hub to validate against

## Relation role

- responds to, if any: `../../../specifications/v1-small-executable-support.md`
- relation type: extends
- backlink expected in: `index.md`, `iteration-2.md`

## Context chain followed

- entry artifact: `../bootstrap-a1.md`
- upstream artifacts read: `../../../protocols/v3/README.md`, `../../../protocols/v3/rule-registry.json`, `../../../protocols/v3/artifact-filename-convention.md`, `../../../specifications/v1-small-executable-support.md`
- neighboring validations / alternatives / counter-proposals read: none yet in this basin
- why this chain was enough: Step 2 is about opening the proposal field, not selecting a final rule surface

## Tension pressure

- named tension basin: `protocol-derived-lint-scope`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`
- source concept(s) / principle(s) / invariant(s): protocol reuse requirement, automation boundary, exact v1 checks, step-by-step implementation plan
- decision rule: propose rule-surface shape before code so implementation stays protocol-derived
- alternatives considered: jump directly to `v1-lint-rules.md`; jump directly to implementation code
- chosen proposal because: a proposal field lets the validator compare multiple angles before the rule surface hardens

## PROPOSAL

- proposed continuation: write `v1-lint-rules.md` as a strict mapping surface with one entry per v1 check group, each entry listing protocol sources, inputs, check, severities, and non-checks
- why this over alternatives: it gives the implementation phase a stable executable contract without overspecifying later phases
- expected effect on coherence: tighter derivation from `protocols/` and less room for implementation drift
- expected effect on returnability: later readers can see why each check exists and where it came from
- likely implementation paths: validators select or refine this shape, then Step 3 writes the actual rule surface
- likely validation questions: is this too rigid, too loose, or missing a needed section for agent-three to validate reliably

## Validation state

- positive validation links: `validation-v1-lint-rule-surface-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
