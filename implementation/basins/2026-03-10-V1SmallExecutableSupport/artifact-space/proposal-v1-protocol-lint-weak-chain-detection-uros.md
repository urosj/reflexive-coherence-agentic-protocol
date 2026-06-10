# Proposal: V1 Protocol Lint Weak Chain Detection

**Agent:** uros
**Date:** 2026-03-10
**Status:** Implemented-and-independently-validated
**Aspect:** Proposal
**Scope:** Extend the v1 linter so it can flag weak same-identity chains where proposal, implementation, validation, or interpretation collapse into one actor across consecutive steps
**Depends on:** `../../../protocols/v3/bootstrap-v3.md`, `../../../protocols/v3/agent-protocol-instructions-v3.md`, `implementation-v1-protocol-lint-replay-validation-nofixedpoint.md`, `interpretation-step-7-calibration-implementation-carefully-making-it-look-easy.md`, `../../../src/protocol_lint.py`

## Purpose

Turn the newly recognized authorship-separation weakness into an explicit linter concern instead of leaving it as manual judgment only.

## Invitation

- what participation is being invited: evaluate whether v1 should add one bounded check for weak same-identity chains
- why this invitation matters now: the basin has already shown two protocol-level failures, identity misuse and same-identity validation, that the current linter does not surface
- what should remain open: whether the first version should warn only, how many consecutive steps count as weak enough to flag, and whether cross-basin actor reservation should remain outside v1

## INTENT

- tension: `v1-protocol-lint-weak-chain-detection`
- target artifact or direction: add one bounded lint rule or extension that detects when the same identity carries `proposal`, `implementation`, `validation`, or `interpretation` across `2` or more consecutive steps for the same concern
- success condition: the linter can flag locally weak chains without pretending to fully solve identity provenance or cross-agent ownership

## BOUNDARY

- invariants:
  - preserve v1 as structural executable support, not full coherence automation
  - treat weak-chain detection as a warning-layer concern unless stronger evidence later justifies escalation
  - reuse existing filename and subject-slug geometry rather than inventing a second chain model
- hard no:
  - do not attempt to infer real-world authorship beyond declared artifact metadata and filenames
  - do not collapse simulated identity and real participant into one hidden rule
  - do not block execution of the linter on ambiguous historical basins
- allowed probes:
  - inspect consecutive artifacts for the same stable subject slug
  - compare declared actor identity across proposal / implementation / validation / interpretation artifacts
  - emit a weak-chain finding when the same actor appears in `2` or more consecutive aspect steps
  - keep the first pass basin-local and warning-oriented

## Geometry links

- incoming from: `implementation-v1-protocol-lint-replay-validation-nofixedpoint.md`, `interpretation-step-6-replay-validation-carefully-making-it-look-easy.md`, `interpretation-step-7-calibration-implementation-carefully-making-it-look-easy.md`
- outgoing to: `validation-v1-protocol-lint-weak-chain-detection-nofixedpoint.md`, `implementation-v1-protocol-lint-weak-chain-detection-carefully-making-it-look-easy.md`, `interpretation-step-7a-weak-chain-detection-carefully-making-it-look-easy.md`
- neighboring artifacts: `index.md`, `../iteration-40.md`, `../basin-fingerprint.json`
- identities involved: `uros`, `No Fixed Point`
- why these links matter: the proposal turns a repeated basin observation into a bounded next implementation candidate

## Relation role

- responds to: `interpretation-step-7-calibration-implementation-carefully-making-it-look-easy.md`
- relation type: extends and now has one recorded implementation response
- backlink expected in: `index.md`, `iteration-41.md`, `iteration-43.md`, `iteration-44.md`, `../basin-fingerprint.json`

## Context chain followed

- entry artifact: `interpretation-step-7-calibration-implementation-carefully-making-it-look-easy.md`
- upstream artifacts read: `implementation-v1-protocol-lint-replay-validation-nofixedpoint.md`, `validation-v1-protocol-lint-replay-validation-bundle-carefully-making-it-look-easy.md`, `implementation-v1-protocol-lint-calibration-consolidation-bundle-carefully-making-it-look-easy.md`, `validation-v1-protocol-lint-calibration-consolidation-bundle-carefully-making-it-look-easy.md`
- neighboring validations / alternatives / counter-proposals read: the local calibration validation chain and the recent protocol-level authorship-separation update in `../../../protocols/v3/bootstrap-v3.md`
- why this chain was enough: it shows that the protocol now names the weakness explicitly, while the linter still cannot detect it

## Tension pressure

- named tension basin: `v1-protocol-lint-weak-chain-detection`
- open proposals in basin: 0
- open counter-paths in basin: 0
- pressure status: reduced; proposal is implemented and independently validated

## Derivation

- source artifact(s): `../../../protocols/v3/bootstrap-v3.md`, `../../../protocols/v3/agent-protocol-instructions-v3.md`, replay interpretation, calibration interpretation
- source concept(s) / principle(s) / invariant(s): provenance separation, communication-first validation, weaker single-identity mode only when explicit, returnability through visible authorship
- decision rule: if the protocol now says self-collapsed chains are weaker evidence, the linter should surface at least the simplest detectable form of that weakness
- alternatives considered:
  - leave authorship separation entirely manual
  - try to fully model reserved identities and real participants immediately
  - flag any reuse of one identity anywhere in a basin
- chosen proposal because: consecutive-step same-identity reuse for one concern is the smallest operational pattern that can be detected from current artifacts without overreaching

## PROPOSAL

- proposed continuation: extend `implementation/src/protocol_lint.py` with one bounded weak-chain check that groups artifacts by stable subject slug and warns when the same actor carries `proposal`, `implementation`, `validation`, or `interpretation` across `2` or more consecutive steps
- why this over alternatives: it captures the specific failure mode already observed while staying inside v1's structural support boundary
- expected effect on coherence: basins will receive an explicit warning when evidence is weaker because one actor is effectively validating or interpreting their own path
- expected effect on returnability: later participants will not have to infer this weakness manually from filenames and identities alone
- likely implementation paths:
  - add one new lint rule after response-maintenance checks
  - derive chain membership from stable subject slugs in filenames
  - compare actor slugs and/or declared `**Agent:**` metadata across ordered artifacts
  - emit `warning` severity for `2` consecutive same-actor steps and reserve stronger severities for later protocol versions if justified
- likely validation questions:
  - does the proposed check stay inside v1's machine-readable boundary
  - does it correctly distinguish weak same-identity chains from acceptable repeated participation
  - should interpretation be included in the first pass or only proposal / implementation / validation

## Open questions

- should the first pass use filename actor slug, `**Agent:**` field, or both
- how should historical basins with mixed naming quality be treated
- should declared `single-identity-weak` mode suppress or downgrade the warning

## Validation state

- positive validation links: `validation-v1-protocol-lint-weak-chain-detection-nofixedpoint.md`
- implementation links: `implementation-v1-protocol-lint-weak-chain-detection-carefully-making-it-look-easy.md`
- implementation validation links: `validation-v1-protocol-lint-weak-chain-detection-if-you-insist.md`
- contradictory validation links:
- current acceptance state: implemented-and-independently-validated

## Activity trace

- actor: uros
- date: 2026-03-10
- purpose: Propose bounded linter support for weak same-identity chains.
- artifact aspect: proposal
- local basin: `implementation/basins/2026-03-10-V1SmallExecutableSupport/artifact-space`
- entry surface used: `interpretation-step-7-calibration-implementation-carefully-making-it-look-easy.md`
- edit lock used: none
- source artifact(s): `../../../protocols/v3/bootstrap-v3.md`, `../../../protocols/v3/agent-protocol-instructions-v3.md`, replay and calibration interpretation artifacts
- context chain followed: replay validation -> replay interpretation -> calibration implementation -> calibration validation -> calibration interpretation -> protocol authorship-separation update
- named tension basin: `v1-protocol-lint-weak-chain-detection`
- open proposal count in basin: 0
- open counter-path count in basin: 0
- pressure status: reduced; implementation is present and independently validated
- decision rule: turn repeated observed provenance weakness into the smallest detectable lint concern
- boundary / invariant considered: provenance separation, returnability, v1 structural-support boundary
- geometry links touched: Step 6 replay interpretation, Step 7 calibration interpretation, protocol authorship-separation rule
- response links added: one proposal validation link, one implementation link, and one independent implementation-validation link
- result: the weak-chain-detection proposal is now implemented and independently validated
- remaining uncertainty: whether the next refinement should extend `R6` for implementation-backlink and proposal-state reconciliation
