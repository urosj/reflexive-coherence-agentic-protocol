# Proposal: V1 Fingerprint Schema Entry Legibility

**Agent:** This Should Feel Easier To Enter
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep the schema understandable enough that weaker agents can use validation feedback
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a schema shape and validation style that supports re-entry rather than adding opaque machine errors.

## Invitation

- what participation is being invited: validation of the schema’s legibility and the likely usefulness of schema-based error messages
- why this invitation matters now: machine-readable correctness that produces unreadable failures does not help the basin
- what should remain open: how much human-facing explanation belongs in the schema versus in the linter

## INTENT

- tension: `v1-fingerprint-schema-entry-legibility`
- target artifact or direction: legible use of `basin-fingerprint.schema.json` in the v1 flow
- success condition: schema constraints remain simple enough that later lint messages can explain them cleanly

## BOUNDARY

- invariants: optimize for usable error translation, keep key names recognizable, avoid schema cleverness
- hard no: dense schema tricks that only make sense to a schema author
- allowed probes: descriptions, stable names, straightforward constraints

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`, `../../src/v1-lint-rules.md`
- outgoing to: later lint messaging and schema implementation
- neighboring artifacts: schema shape and adoption-boundary proposals
- identities involved: `This Should Feel Easier To Enter`
- why these links matter: schema errors will eventually surface through lint findings seen by weaker participants

## Relation role

- responds to, if any: `proposal-v1-fingerprint-schema-surface-nofixedpoint.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-9.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../src/v1-lint-rules.md`, `../../../protocols/v3/templates/basin-fingerprint.template.json`, `../basin-fingerprint.json`
- neighboring validations / alternatives / counter-proposals read: none yet in the schema field
- why this chain was enough: entry cost and error legibility are the central concerns for this angle

## Tension pressure

- named tension basin: `v1-fingerprint-schema-entry-legibility`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, `../../src/v1-lint-rules.md`
- source concept(s) / principle(s) / invariant(s): communication-first support, re-entry support, readable findings
- decision rule: schema should stay simple enough that later lint messages can explain violations clearly
- alternatives considered: dense schema with intricate conditions; almost-empty schema that teaches nothing
- chosen proposal because: legible structure supports weaker-agent pickup and repair

## PROPOSAL

- proposed continuation: keep constraints straightforward, mirror familiar field names, and rely on the linter for most human-facing repair hints rather than burying complexity in the schema
- why this over alternatives: it preserves the boundary between machine validation and communicative guidance
- expected effect on coherence: schema remains an aid rather than another opaque subsystem
- expected effect on returnability: future readers can understand schema failures more easily
- likely implementation paths: add clear descriptions where helpful and avoid advanced schema constructs in v1
- likely validation questions: whether the schema is still informative enough if it stays this simple

## Validation state

- positive validation links: `validation-v1-fingerprint-schema-entry-legibility-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
