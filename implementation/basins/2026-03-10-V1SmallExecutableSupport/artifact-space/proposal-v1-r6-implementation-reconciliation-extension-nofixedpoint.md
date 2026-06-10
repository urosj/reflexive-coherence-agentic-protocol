# Proposal: Extend R6 for Implementation Reconciliation

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Validated-mixed-preference
**Aspect:** Proposal
**Scope:** Extend `R6_RESPONSE_MAINTENANCE_BASICS` so it also catches missing implementation backlinks and stale proposal acceptance state after implementation lands
**Depends on:** `implementation-v1-protocol-lint-weak-chain-detection-carefully-making-it-look-easy.md`, `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`, `../../../src/protocol_lint.py`, `../../../src/v1-lint-rules.md`

## Purpose

Turn the just-observed proposal-to-implementation reconciliation gap into an explicit linted response-maintenance check without adding another top-level rule too early.

## Invitation

- what participation is being invited: choose whether the missing proposal-to-implementation backlink/state check should live inside `R6`
- why this invitation matters now: the basin showed a concrete failure where summaries knew an implementation existed but the target proposal still looked stale
- what should remain open: whether implementation-state reconciliation is best treated as part of response maintenance or as its own small rule

## INTENT

- tension: `v1-implementation-reconciliation-gap`
- target artifact or direction: extend `R6_RESPONSE_MAINTENANCE_BASICS`
- success condition: the linter catches the exact drift just experienced when a proposal has been implemented but does not record the implementation link or updated acceptance state

## BOUNDARY

- invariants:
  - keep v1 small and structural
  - reuse the existing response-maintenance category if the new check is conceptually the same kind of duty
  - avoid semantic judgment about whether implementation was good
- hard no:
  - do not require interpretation links in this first pass
  - do not infer implementation relationships that are not visible from `Depends on` or filenames
  - do not mutate proposal files automatically
- allowed probes:
  - inspect `implementation-*.md` artifacts and their `Depends on` targets
  - verify that target proposals record implementation links
  - verify that target proposals do not remain in a pre-implementation acceptance state once implementation exists
  - emit `warning` for stale summary state and `error` only for missing concrete implementation backlink if the target is explicit

## Geometry links

- incoming from: `implementation-v1-protocol-lint-weak-chain-detection-carefully-making-it-look-easy.md`, `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- outgoing to: `validation-v1-r6-implementation-reconciliation-extension-carefully-making-it-look-easy.md`, `validation-v1-r6-implementation-reconciliation-extension-we-should-probably-break-this-first.md`, `proposal-v1-implementation-reconciliation-consolidation-carefully-making-it-look-easy.md`, `proposal-v1-implementation-reconciliation-consolidation-we-should-probably-break-this-first.md`, and possible future implementation of an `R6` extension
- neighboring artifacts: `index.md`, `../iteration-45.md`, `../basin-fingerprint.json`
- identities involved: `No Fixed Point`
- why these links matter: the proposal arises directly from a real Step 7A maintenance failure discovered during independent validation

## Relation role

- responds to: `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- relation type: extends
- backlink expected in: `index.md`, `iteration-46.md`, `iteration-47.md`, `iteration-49.md`, `iteration-50.md`, `iteration-52.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- upstream artifacts read: `implementation-v1-protocol-lint-weak-chain-detection-carefully-making-it-look-easy.md`, `proposal-v1-protocol-lint-weak-chain-detection-uros.md`, `interpretation-step-7a-weak-chain-detection-carefully-making-it-look-easy.md`
- neighboring validations / alternatives / counter-proposals read: current `R6` behavior in `../../../src/v1-lint-rules.md` and the actual stale proposal state observed before cleanup
- why this chain was enough: it exposes one concrete blind spot in a rule family already intended to enforce response maintenance

## Tension pressure

- named tension basin: `v1-implementation-reconciliation-gap`
- open proposals in basin: 2
- open counter-paths in basin: 0
- pressure status: low and comparative

## Derivation

- source artifact(s): Step 7A implementation validation chain and the observed missed lint case
- source concept(s) / principle(s) / invariant(s): response maintenance, summary synchronization, target artifact returnability
- decision rule: because the failure was a response-maintenance failure, try first to strengthen the existing response-maintenance rule instead of proliferating rule count
- alternatives considered:
  - add a new dedicated rule
  - leave the blind spot manual
  - make proposal state reconciliation part of a future broader graph audit only
- chosen proposal because: it is the smallest possible refinement if the problem is genuinely just an under-covered branch of `R6`

## PROPOSAL

- proposed continuation: extend `R6_RESPONSE_MAINTENANCE_BASICS` so that when an implementation artifact explicitly depends on a proposal, the target proposal must:
  - record the implementation link
  - not remain in a purely pre-implementation state such as `validated`
- exact checks to add:
  - for each `implementation-*.md`, extract explicit `Depends on` targets
  - if a target proposal exists, require the implementation filename to appear in the proposal
  - if the proposal status or acceptance state still implies “validated only”, emit a stale-state finding
- why this over alternatives: it keeps all direct response-maintenance duties in one rule family
- expected effect on coherence: fewer cases where basin summaries and target artifacts disagree about implementation reality
- expected effect on returnability: a reader entering the proposal itself can trust its state instead of reconstructing reality from the index
- likely implementation paths:
  - extend `check_r6_response_maintenance_basics(...)`
  - add one or two focused tests for missing implementation link and stale proposal state
  - update `implementation/src/v1-lint-rules.md`
- likely validation questions:
  - is implementation reconciliation truly just response maintenance
  - do `error` versus `warning` severities land in the right places
  - does this make `R6` too overloaded compared with a small dedicated rule

## Open questions

- should missing implementation backlink be `error` or `warning`
- which proposal acceptance states count as clearly stale after implementation appears
- should interpretation linkage remain outside this first refinement

## Validation state

- positive validation links: `validation-v1-r6-implementation-reconciliation-extension-carefully-making-it-look-easy.md`, `validation-v1-r6-implementation-reconciliation-extension-we-should-probably-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated-with-preference-divergence

## Activity trace

- actor: No Fixed Point
- date: 2026-03-10
- purpose: Propose the smallest possible lint refinement for proposal-to-implementation reconciliation drift.
- artifact aspect: proposal
- local basin: `implementation/basins/2026-03-10-V1SmallExecutableSupport/artifact-space`
- entry surface used: `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- edit lock used: none
- source artifact(s): Step 7A implementation chain and current `R6` rule surface
- context chain followed: Step 7A implementation -> independent validation -> observed missed lint case -> current R6 definition
- named tension basin: `v1-implementation-reconciliation-gap`
- open proposal count in basin: 2
- open counter-path count in basin: 0
- pressure status: low and comparative
- decision rule: prefer extending an existing rule if the missed case is already conceptually within its scope
- boundary / invariant considered: response maintenance, returnability, v1 minimality
- geometry links touched: Step 7A chain and current R6 rule surface
- response links added: one new refinement proposal
- result: one concrete extension path now exists for R6-based reconciliation checking
- remaining uncertainty: whether rule overloading would make the linter less legible than a separate small rule
