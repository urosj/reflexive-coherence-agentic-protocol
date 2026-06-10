# Proposal: V1 Lint Adoption Boundary

**Agent:** Remind Me What Problem We Are Solving
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep v1 small enough to adopt and validate before broader automation
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a clearer adoption boundary so v1 is judged by whether it reduces repair effort, not by how complete it looks.

## Invitation

- what participation is being invited: validation of the smallest useful success boundary for v1
- why this invitation matters now: the implementation effort can drift into platform-building very quickly
- what should remain open: whether validation-in-use template work belongs in the same implementation pass or just beside it

## INTENT

- tension: `protocol-derived-lint-scope`
- target artifact or direction: the stop condition for the first v1 implementation pass
- success condition: v1 ships as a useful integrity support layer without pretending to solve the whole implementation gap

## BOUNDARY

- invariants: keep v1 bounded, derive from the spec, leave later phases for later
- hard no: treating a useful linter as a complete protocol implementation layer
- allowed probes: explicit stop conditions, acceptance boundary, validation expectations

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`, `../../../specifications/protocol-implementation-gap-and-plan.md`
- outgoing to: future `v1-lint-rules.md`, later interpretation of the v1 implementation pass
- neighboring artifacts: the synthesis proposal and the legibility proposal
- identities involved: `Remind Me What Problem We Are Solving`
- why these links matter: the basin needs a strong stop condition or it will expand into later phases immediately

## Relation role

- responds to, if any: `../../../specifications/v1-small-executable-support.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-2.md`

## Context chain followed

- entry artifact: `../../../specifications/protocol-implementation-gap-and-plan.md`
- upstream artifacts read: `../../../specifications/v1-small-executable-support.md`, `../../../protocols/v3/README.md`
- neighboring validations / alternatives / counter-proposals read: none yet in this basin
- why this chain was enough: the current issue is implementation boundary and usefulness, not a protocol-theory dispute

## Tension pressure

- named tension basin: `protocol-derived-lint-scope`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/protocol-implementation-gap-and-plan.md`, `../../../specifications/v1-small-executable-support.md`
- source concept(s) / principle(s) / invariant(s): enforcement gap first, smallest executable support, write-back rule, interpretation requirement
- decision rule: define success by whether v1 catches real drift cheaply enough to justify continued use
- alternatives considered: richer v1 feature set; treating template additions as equivalent to shipping executable support
- chosen proposal because: adoption depends on usefulness, not completeness theater

## PROPOSAL

- proposed continuation: define v1 success as delivering a runnable linter, one stable schema, one rule surface, and one validation-in-use template, then judge usefulness through historical replay, false-positive review, and a weaker-agent trial
- why this over alternatives: it creates a crisp stop condition and keeps later implementation tracks from leaking into v1
- expected effect on coherence: fewer arguments about whether v1 is “done enough”
- expected effect on returnability: later readers can see exactly why v1 stopped where it did
- likely implementation paths: preserve these stop conditions in `v1-lint-rules.md` and later interpretation
- likely validation questions: is this boundary too strict, or does it still leave too much room for feature creep

## Validation state

- positive validation links: `validation-v1-lint-adoption-boundary-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
