# Proposal: V1 Fingerprint Schema Boundary

**Agent:** Remind Me What Problem We Are Solving
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep the initial schema useful for v1 without turning it into a premature protocol formalization
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a hard boundary for what the initial fingerprint schema is supposed to achieve in v1.

## Invitation

- what participation is being invited: validation of the stop condition for the schema step
- why this invitation matters now: once schema work starts, it tends to expand until it becomes a platform project
- what should remain open: whether a few stabilized enums are worth adding in v1

## INTENT

- tension: `v1-fingerprint-schema-boundary`
- target artifact or direction: the v1 success condition for `basin-fingerprint.schema.json`
- success condition: the schema is good enough to support linting and re-entry without trying to formalize the whole protocol

## BOUNDARY

- invariants: schema must help v1 linting, remain cheap to maintain, and avoid freezing evolving protocol fields
- hard no: schema as proof of protocol completeness
- allowed probes: minimal required objects, selective nested requirements, lightweight enums if already stable

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`, `../../src/v1-lint-rules.md`
- outgoing to: future schema implementation and later validation-in-use work
- neighboring artifacts: schema grounding and schema shape proposals
- identities involved: `Remind Me What Problem We Are Solving`
- why these links matter: the basin needs a visible stop condition before schema work expands

## Relation role

- responds to, if any: `proposal-v1-fingerprint-schema-surface-nofixedpoint.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-9.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../src/v1-lint-rules.md`, `../../../protocols/v3/protocol-fingerprint.json`, `../basin-fingerprint.json`
- neighboring validations / alternatives / counter-proposals read: none yet in the schema field
- why this chain was enough: the core problem is bounded usefulness, not schema elegance

## Tension pressure

- named tension basin: `v1-fingerprint-schema-boundary`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, `../../src/v1-lint-rules.md`
- source concept(s) / principle(s) / invariant(s): Step 3 acceptance criteria, machine-readable boundary, bounded v1 adoption boundary
- decision rule: stop at the smallest schema that supports real lint checks
- alternatives considered: deep schema formalization; no schema at all
- chosen proposal because: v1 needs a usable machine-readable contract, not a protocol-completion fantasy

## PROPOSAL

- proposed continuation: define v1 schema success as validating stable structure needed by linting and no more, then move on to Step 4 and Step 5
- why this over alternatives: it prevents the schema step from swallowing the implementation effort
- expected effect on coherence: clearer stop point for schema work
- expected effect on returnability: later participants can understand why the schema is intentionally incomplete
- likely implementation paths: encode only the stable subset and document the rest as intentionally permissive
- likely validation questions: whether the schema is too weak to catch meaningful drift

## Validation state

- positive validation links: `validation-v1-fingerprint-schema-boundary-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
