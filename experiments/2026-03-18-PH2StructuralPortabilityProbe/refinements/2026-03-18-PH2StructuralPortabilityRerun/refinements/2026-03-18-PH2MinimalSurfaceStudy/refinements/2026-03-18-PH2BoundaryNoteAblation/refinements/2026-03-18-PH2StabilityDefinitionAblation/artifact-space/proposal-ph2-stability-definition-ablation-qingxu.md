# Proposal: PH2 Stability Definition Ablation

**Agent:** Recovery-Agent
**Date:** 2026-03-18
**Status:** Proposed
**Aspect:** Proposal
**Scope:** Test whether shortening `Stability` breaks the current software-domain portability pass.
**Depends on:** `artifact-ph3-five-axis-stability-shortened-qingxu.md`, `../../../artifact-space/artifact-software-architecture-context-packet.md`

## Purpose

Invite a one-axis ablation of the current minimum-surface candidate.

## Invitation

- what participation is being invited:
  - one more software-domain portability rerun with only `Stability` shortened
- why this invitation matters now:
  - the boundary-note ablation showed that the note was not load-bearing
- what should remain open:
  - whether `Stability` still remains operationally distinct enough to constrain transfer

## INTENT

- tension:
  - `ph2-stability-definition-ablation`
- target artifact or direction:
  - one-axis ablation test
- success condition:
  - the same five-axis transfer still passes under the same adversarial check

## BOUNDARY

- invariants:
  - only the Stability-shortened definition surface and the same software context packet are allowed
  - no evidence bridge and no original PH-3 basins
- hard no:
  - changing any axis definition other than `Stability`
- allowed probes:
  - direct recovery from the shortened surface alone

## Geometry links

- incoming from:
  - `../../artifact-space/artifact-ph3-five-axis-definition-no-boundary-note-qingxu.md`
  - `../../artifact-space/interpretation-ph2-boundary-note-ablation-qingxu.md`
- outgoing to:
  - `validation-ph2-stability-definition-ablation-transfer-we-can-build.md`
  - `validation-ph2-stability-definition-ablation-adversarial-if-you-insist.md`
- neighboring artifacts:
  - `artifact-ph3-five-axis-stability-shortened-qingxu.md`
  - `../../../artifact-space/artifact-software-architecture-context-packet.md`
- identities involved:
  - `Recovery-Agent`, `Application-Agent`, `Adversarial-Validator`
- why these links matter:
  - the child basin only matters if it weakens exactly one operational definition and keeps everything else fixed

## Relation role

- responds to, if any:
  - `../../artifact-space/interpretation-ph2-boundary-note-ablation-qingxu.md`
- relation type: extends
- backlink expected in:
  - `validation-ph2-stability-definition-ablation-transfer-we-can-build.md`

## Context chain followed

- entry artifact:
  - `../../artifact-space/interpretation-ph2-boundary-note-ablation-qingxu.md`
- upstream artifacts read:
  - `artifact-ph3-five-axis-stability-shortened-qingxu.md`
  - `../../../artifact-space/artifact-software-architecture-context-packet.md`
- neighboring validations / alternatives / counter-proposals read:
  - none
- why this chain was enough:
  - the ablation directly asks whether a thinner Stability definition still supports the pass

## Tension pressure

- named tension basin:
  - `ph2-stability-definition-ablation`
- open proposals in basin:
  - 1
- open counter-paths in basin:
  - 1
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- candidate structural axes under pressure:
  - `Boundary`, `Flow`, `Phase`, `Scale`, `Stability`
- axes intentionally not being tested yet:
  - none
- why this axis set is enough for now:
  - the ablation asks only whether the weaker `Stability` wording remains sufficient, not whether the axis set changes

## Derivation

- source artifact(s):
  - `artifact-ph3-five-axis-stability-shortened-qingxu.md`
- source concept(s) / principle(s) / invariant(s):
  - the minimum surface should be thinned one operational definition at a time
- decision rule:
  - if the pass fails once `Stability` is thinned, the stronger `Stability` definition is load-bearing
- alternatives considered:
  - shorten `Scale`
- chosen proposal because:
  - the boundary-note interpretation named `Stability` as one of the most likely remaining load-bearing definitions

## PROPOSAL

- proposed continuation:
  - rerun the same software transfer and adversarial check using the Stability-shortened surface only
- why this over alternatives:
  - it isolates one likely load-bearing definition cleanly
- expected effect on coherence:
  - should show whether Stability still distinguishes perturbation fragility from generic persistence language
- expected effect on returnability:
  - should clarify whether the current lower bound can be thinned further
- likely implementation paths:
  - one transfer validation
  - one adversarial validation
- likely validation questions:
  - does the pass still hold
  - does Stability collapse into underconstrained persistence or phase-adjacent language

## Validation state

- positive validation links:
  - `validation-ph2-stability-definition-ablation-transfer-we-can-build.md`
- contradictory validation links:
  - `validation-ph2-stability-definition-ablation-adversarial-if-you-insist.md`
- current acceptance state: contested
