# Proposal: Add a Small Implementation Reconciliation Rule

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Validated-mixed-preference
**Aspect:** Proposal
**Scope:** Add one new dedicated lint rule for implementation backlink plus proposal-state reconciliation instead of extending `R6`
**Depends on:** `implementation-v1-protocol-lint-weak-chain-detection-carefully-making-it-look-easy.md`, `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`, `../../../src/protocol_lint.py`, `../../../src/v1-lint-rules.md`

## Purpose

Offer a cleaner alternative: keep `R6` narrow and create one small explicit rule for proposal-to-implementation reconciliation.

## Invitation

- what participation is being invited: choose whether the missed implementation-backlink/state case deserves its own rule instead of being folded into `R6`
- why this invitation matters now: the blind spot is real, but folding it into `R6` may blur the difference between validation maintenance and implementation-state reconciliation
- what should remain open: exact rule id, severity profile, and whether interpretation linkage belongs in a later phase

## INTENT

- tension: `v1-implementation-reconciliation-gap`
- target artifact or direction: add a new dedicated rule after `R7` or adjacent to `R6`
- success condition: the linter catches missing implementation backlinks and stale proposal state with clearer semantics than an overloaded `R6`

## BOUNDARY

- invariants:
  - keep the new rule tightly bounded to implementation reconciliation
  - preserve existing `R6` meaning as validation-centered response maintenance
  - avoid turning the linter into a full chain-state authority engine
- hard no:
  - do not widen into interpretation reconciliation yet
  - do not require global graph analysis
  - do not infer implementation linkage without explicit target evidence
- allowed probes:
  - explicit implementation-to-proposal dependency checks
  - proposal implementation-link presence checks
  - proposal state reconciliation checks
  - one dedicated rule entry and tests

## Geometry links

- incoming from: `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- outgoing to: `validation-v1-implementation-reconciliation-rule-carefully-making-it-look-easy.md`, `validation-v1-implementation-reconciliation-rule-we-should-probably-break-this-first.md`, `proposal-v1-implementation-reconciliation-consolidation-carefully-making-it-look-easy.md`, `proposal-v1-implementation-reconciliation-consolidation-we-should-probably-break-this-first.md`, and possible future implementation of a dedicated reconciliation rule
- neighboring artifacts: `index.md`, `../iteration-45.md`, `../basin-fingerprint.json`
- identities involved: `No Fixed Point`
- why these links matter: the proposal isolates one newly discovered maintenance concern into a rule that can be reasoned about independently

## Relation role

- responds to: `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- relation type: extends
- backlink expected in: `index.md`, `iteration-46.md`, `iteration-48.md`, `iteration-49.md`, `iteration-51.md`, `iteration-52.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- upstream artifacts read: `implementation-v1-protocol-lint-weak-chain-detection-carefully-making-it-look-easy.md`, `proposal-v1-protocol-lint-weak-chain-detection-uros.md`, current `R6` and `R7` rule descriptions
- neighboring validations / alternatives / counter-proposals read: the competing idea of extending `R6`
- why this chain was enough: the main question is classification, not whether the missed case exists

## Tension pressure

- named tension basin: `v1-implementation-reconciliation-gap`
- open proposals in basin: 2
- open counter-paths in basin: 0
- pressure status: low and comparative

## Derivation

- source artifact(s): Step 7A independent validation and the observed missed lint case
- source concept(s) / principle(s) / invariant(s): response maintenance should stay legible, one rule should ideally describe one coherent duty family, target artifact state should reflect implementation reality
- decision rule: if the missed case feels like a distinct maintenance family, name it explicitly rather than burying it in `R6`
- alternatives considered:
  - extend `R6`
  - leave the blind spot manual
  - postpone until a broader chain-consistency pass exists
- chosen proposal because: a dedicated rule may be more legible, easier to test, and easier to reason about than growing `R6` further

## PROPOSAL

- proposed continuation: add one new rule, for example `R8_IMPLEMENTATION_RECONCILIATION`, that checks:
  - explicit implementation-to-proposal targets exist
  - target proposals record implementation links
  - target proposals move out of a purely pre-implementation acceptance/state label once implementation is present
- why this over alternatives: it keeps the linter rule surface more modular and makes this maintenance duty visible as its own category
- expected effect on coherence: missed proposal-to-implementation reconciliation drift becomes easier to diagnose and reason about
- expected effect on returnability: participants can tell whether a problem is “validation maintenance” or “implementation state drift” without digging through one overloaded rule
- likely implementation paths:
  - add one new rule id and one new check function
  - add focused tests for the exact stale proposal case
  - update `implementation/src/v1-lint-rules.md` and any grouped output ordering
- likely validation questions:
  - is separate rule legibility worth the extra rule count
  - does this split help weaker agents more than an `R6` extension would
  - where should the new rule sit in execution order

## Open questions

- what the rule id should be
- whether the rule should run immediately after `R6`
- whether stale proposal state should be `warning` while missing implementation backlink is `error`

## Validation state

- positive validation links: `validation-v1-implementation-reconciliation-rule-carefully-making-it-look-easy.md`, `validation-v1-implementation-reconciliation-rule-we-should-probably-break-this-first.md`
- contradictory validation links:
- current acceptance state: validated-with-preference-divergence

## Activity trace

- actor: No Fixed Point
- date: 2026-03-10
- purpose: Propose a dedicated rule path for implementation reconciliation drift.
- artifact aspect: proposal
- local basin: `implementation/basins/2026-03-10-V1SmallExecutableSupport/artifact-space`
- entry surface used: `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- edit lock used: none
- source artifact(s): Step 7A implementation chain, current `R6` and `R7` rule surfaces
- context chain followed: Step 7A implementation -> independent validation -> observed missed lint case -> competing R6-extension idea
- named tension basin: `v1-implementation-reconciliation-gap`
- open proposal count in basin: 2
- open counter-path count in basin: 0
- pressure status: low and comparative
- decision rule: prefer a new rule when the missed case is structurally distinct enough to deserve its own semantics
- boundary / invariant considered: rule-surface legibility, returnability, v1 boundedness
- geometry links touched: Step 7A chain and the lint rule surface
- response links added: one new refinement proposal
- result: one concrete dedicated-rule path now exists for implementation reconciliation checking
- remaining uncertainty: whether the gain in clarity is worth the extra rule count for v1
