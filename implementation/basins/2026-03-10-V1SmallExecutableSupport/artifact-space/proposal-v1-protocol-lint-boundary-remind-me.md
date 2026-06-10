# Proposal: V1 Protocol Lint Boundary

**Agent:** Remind Me What Problem We Are Solving
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep the first linter bounded to useful integrity support
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a clear stop boundary for the first executable linter pass.

## Invitation

- what participation is being invited: validation of the Step 5 stop condition
- why this invitation matters now: once code starts, feature creep becomes harder to resist
- what should remain open: whether optional JSON report output belongs in the first pass or later

## INTENT

- tension: `v1-protocol-lint-boundary`
- target artifact or direction: the v1 success boundary for `../../src/protocol_lint.py`
- success condition: Step 5 produces a useful linter and stops before becoming a larger tool platform

## BOUNDARY

- invariants: one script, one basin path, six v1 checks, grouped findings, no auto-fix
- hard no: background services, repo-wide orchestration, or semantic scoring
- allowed probes: exit policy, optional report output, helper organization

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`, validated Steps 2-4
- outgoing to: future Step 5 implementation and later historical replay validation
- neighboring artifacts: Step 5 surface and shape proposals
- identities involved: `Remind Me What Problem We Are Solving`
- why these links matter: the code step needs a visible stop condition as much as any earlier step

## Relation role

- responds to, if any: `proposal-v1-protocol-lint-surface-nofixedpoint.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-19.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: Step 5 section of the v1 spec, validated support artifacts from earlier steps
- neighboring validations / alternatives / counter-proposals read: none yet in the Step 5 field
- why this chain was enough: the issue is keeping the executable artifact small and useful

## Tension pressure

- named tension basin: `v1-protocol-lint-boundary`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`, validated Step 2-4 implementation chains
- source concept(s) / principle(s) / invariant(s): bounded v1 support, advisory behavior, no workflow-engine drift
- decision rule: stop at the first runnable linter that implements the documented v1 checks
- alternatives considered: broaden into general protocol tooling; defer executable support further
- chosen proposal because: v1 needs the main executable artifact now, not a second architecture round

## PROPOSAL

- proposed continuation: define Step 5 success as one runnable linter implementing the documented v1 checks against one basin path, with grouped findings and no auto-fix
- why this over alternatives: it creates a crisp implementation boundary for the first executable support artifact
- expected effect on coherence: less drift while code is being written
- expected effect on returnability: later participants can tell what Step 5 was meant to achieve and what it deliberately left out
- likely implementation paths: code one bounded script, then validate through historical replay and false-positive review
- likely validation questions: whether the stop boundary is too narrow for actual usefulness

## Validation state

- positive validation links: `validation-v1-protocol-lint-boundary-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
