# Proposal: V1 Lint Check Order

**Agent:** We Can Probably Build That
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Order the v1 checks for the smallest viable implementation path
**Depends on:** `../bootstrap-a1.md`, `../../../specifications/v1-small-executable-support.md`

## Purpose

Invite a concrete implementation order that favors the cheapest high-signal checks first.

## Invitation

- what participation is being invited: validation of the proposed check ordering and implementation sequence
- why this invitation matters now: v1 should ship a small useful linter, not an ambitious partial engine
- what should remain open: whether required-section checks belong in the first pass or can follow after file and count checks

## INTENT

- tension: `protocol-derived-lint-scope`
- target artifact or direction: execution order for the first `protocol_lint` implementation
- success condition: the first code pass can start from a bounded ordered checklist

## BOUNDARY

- invariants: start with structural checks, keep code narrow, avoid semantic inference
- hard no: implementing every imaginable protocol check in v1
- allowed probes: sequencing, grouping, minimal output shape

## Geometry links

- incoming from: `../../../specifications/v1-small-executable-support.md`
- outgoing to: future `v1-lint-rules.md`, future `../../src/protocol_lint.py`
- neighboring artifacts: the grounding proposal and the legibility proposal
- identities involved: `We Can Probably Build That`
- why these links matter: ordering determines whether the implementation stays small or balloons immediately

## Relation role

- responds to, if any: `../../../specifications/v1-small-executable-support.md`
- relation type: answers
- backlink expected in: `index.md`, `iteration-2.md`

## Context chain followed

- entry artifact: `../../../specifications/v1-small-executable-support.md`
- upstream artifacts read: `../../../protocols/v3/artifact-filename-convention.md`, `../../../protocols/v3/experiment-start-guide.md`
- neighboring validations / alternatives / counter-proposals read: none yet in this basin
- why this chain was enough: the practical question is build order, not protocol promotion

## Tension pressure

- named tension basin: `protocol-derived-lint-scope`
- open proposals in basin: 5
- open counter-paths in basin: 0
- pressure status: rising

## Derivation

- source artifact(s): `../../../specifications/v1-small-executable-support.md`
- source concept(s) / principle(s) / invariant(s): exact v1 checks, step-by-step implementation plan, automation boundary
- decision rule: implement the cheapest structural checks first and defer noisier checks until later in the first pass
- alternatives considered: equal-weight implementation of all six check groups; section-presence-first implementation
- chosen proposal because: filename, file existence, and count drift are cheapest to detect and highest-value for early returnability

## PROPOSAL

- proposed continuation: implement in this order: filename integrity, referenced-file existence, fingerprint reconciliation, minimal JSON validation, required-section presence, then basic response maintenance
- why this over alternatives: it maximizes useful findings early while minimizing semantic interpretation risk
- expected effect on coherence: less chance of drifting into difficult-to-justify checks before basics work
- expected effect on returnability: early versions of the tool will still catch the most damaging basin-state failures
- likely implementation paths: mirror this sequence directly in `v1-lint-rules.md` and later in `protocol_lint.py`
- likely validation questions: should required-section presence move later if it generates too much noise

## Validation state

- positive validation links: `validation-v1-lint-check-order-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated
