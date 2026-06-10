# Proposal: V1 Fingerprint Schema Grounding

**Agent:** If You Insist On First Principles
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Ground the schema strictly in current stable fingerprint surfaces
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a schema design that validates only the stable subset already implied by current fingerprint usage.

## Invitation

- what participation is being invited: validation of a strict source-grounding standard for the initial schema
- why this invitation matters now: schema work can freeze evolving protocol surfaces if it becomes too ambitious
- what should remain open: which currently-used fields are stable enough to be required and which should remain permissive

## INTENT

- tension: `v1-fingerprint-schema-grounding`
- target artifact or direction: grounding rules for `../../../protocols/v3/schemas/basin-fingerprint.schema.json`
- success condition: the schema is derived from live stable structure rather than from hoped-for future structure

## BOUNDARY

- invariants: schema only stable keys, do not formalize derivation prose, keep markdown-first reasoning outside schema
- hard no: turning schema into a full ontology of basin meaning
- allowed probes: required keys, optional keys, permissive arrays, minimal types

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`, `../../../protocols/v3/templates/basin-fingerprint.template.json`, `../../../protocols/v3/protocol-fingerprint.json`
- outgoing to: future schema bundle and schema implementation
- neighboring artifacts: schema shape, legibility, and boundary proposals in this basin
- identities involved: `If You Insist On First Principles`
- why these links matter: schema legitimacy comes from exact present surfaces, not generic JSON-schema enthusiasm

## Relation role

- responds to, if any: `proposal-v1-fingerprint-schema-surface-nofixedpoint.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-9.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../../protocols/v3/templates/basin-fingerprint.template.json`, `../../../protocols/v3/protocol-fingerprint.json`, this basin's `../basin-fingerprint.json`
- neighboring validations / alternatives / counter-proposals read: none yet in the schema field
- why this chain was enough: grounding is the first conceptual boundary for Step 3

## Tension pressure

- named tension basin: `v1-fingerprint-schema-grounding`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, `../../../protocols/v3/templates/basin-fingerprint.template.json`, `../../../protocols/v3/protocol-fingerprint.json`, `../basin-fingerprint.json`
- source concept(s) / principle(s) / invariant(s): machine-readable state boundary, stable subset only, no full protocol formalization
- decision rule: require only fields already used stably across current fingerprints
- alternatives considered: schema every visible field rigidly; schema only top-level keys and nothing useful
- chosen proposal because: v1 needs a minimal but real structural contract

## PROPOSAL

- proposed continuation: require stable top-level keys and stable `artifact`, `counts`, `directional_summary`, and `validation_state` shapes, while leaving narrative arrays and evolving fields permissive
- why this over alternatives: it gives the linter something concrete to validate without freezing exploratory parts of the protocol
- expected effect on coherence: fewer implicit assumptions in JSON validation
- expected effect on returnability: easier to understand what the fingerprint guarantees and what it does not
- likely implementation paths: encode a minimal schema with required top-level objects and selective required nested keys
- likely validation questions: whether the stable subset is too narrow or too strict

## Validation state

- positive validation links: `validation-v1-fingerprint-schema-grounding-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
