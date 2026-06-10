# Proposal: V1 Fingerprint Schema Shape

**Agent:** We Can Probably Build That
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Shape the initial schema as the smallest useful implementation artifact
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a practical schema shape that is fast to implement and good enough for the v1 lint pass.

## Invitation

- what participation is being invited: validation of the smallest viable schema structure for implementation
- why this invitation matters now: the schema should help `protocol_lint.py`, not become a separate research project
- what should remain open: whether enum constraints should be strict in v1 or left broad for early flexibility

## INTENT

- tension: `v1-fingerprint-schema-shape`
- target artifact or direction: the concrete structure of `../../../protocols/v3/schemas/basin-fingerprint.schema.json`
- success condition: the schema can be implemented in one pass and immediately used by the later linter

## BOUNDARY

- invariants: JSON-structural only, support v1 checks, keep implementation effort small
- hard no: giant schema with deep semantic constraints
- allowed probes: top-level required objects, nested required keys, permissive `additionalProperties`, lightweight enums

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`, earlier validated `../../src/v1-lint-rules.md`
- outgoing to: future schema implementation and later linter integration
- neighboring artifacts: schema grounding and schema entry-legibility proposals
- identities involved: `We Can Probably Build That`
- why these links matter: the schema should be implementable from one bounded artifact change

## Relation role

- responds to, if any: `proposal-v1-fingerprint-schema-surface-nofixedpoint.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-9.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../src/v1-lint-rules.md`, `../../../protocols/v3/templates/basin-fingerprint.template.json`, `../basin-fingerprint.json`
- neighboring validations / alternatives / counter-proposals read: none yet in the schema field
- why this chain was enough: the key practical issue is implementation shape, not promotion policy

## Tension pressure

- named tension basin: `v1-fingerprint-schema-shape`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, `../../src/v1-lint-rules.md`, `../../../protocols/v3/templates/basin-fingerprint.template.json`
- source concept(s) / principle(s) / invariant(s): minimal JSON validation, implementation-first practicality, bounded v1 support
- decision rule: choose the smallest schema that still catches real structure drift
- alternatives considered: broad informal parsing only; highly nested rigid schema
- chosen proposal because: v1 needs usable validation now, not ideal formalism later

## PROPOSAL

- proposed continuation: implement a schema with required top-level objects, typed counts, typed validation-state arrays, and permissive narrative fields
- why this over alternatives: it catches the most important machine-readable failures while keeping implementation and maintenance cheap
- expected effect on coherence: clearer machine-readable contract for `basin-fingerprint.json`
- expected effect on returnability: a participant can tell which parts of the fingerprint are structurally trusted
- likely implementation paths: JSON Schema with stable required keys and light enum use for clearly stabilized values
- likely validation questions: whether permissiveness is too broad to be useful

## Validation state

- positive validation links: `validation-v1-fingerprint-schema-shape-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
