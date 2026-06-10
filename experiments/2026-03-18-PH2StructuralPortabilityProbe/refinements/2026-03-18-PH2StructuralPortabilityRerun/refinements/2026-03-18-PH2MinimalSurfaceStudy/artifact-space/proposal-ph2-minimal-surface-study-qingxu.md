# Proposal: PH2 Minimal Surface Study

**Agent:** Recovery-Agent
**Date:** 2026-03-18
**Status:** Proposed
**Aspect:** Proposal
**Scope:** Test whether one explicit five-axis definition surface is enough for a passed software-domain portability result.
**Depends on:** `artifact-ph3-five-axis-definition-only-surface-qingxu.md`, `../../../artifact-space/artifact-software-architecture-context-packet.md`

## Purpose

Invite a thinner rerun that removes the evidence bridge and keeps only one compressed five-axis definition surface.

## Invitation

- what participation is being invited:
  - one more portability rerun under fixed software-domain and adversarial conditions
- why this invitation matters now:
  - the successful rerun showed what is sufficient, but not what is minimally sufficient
- what should remain open:
  - whether something even thinner than this one-surface definition set could still pass

## INTENT

- tension:
  - `ph2-minimal-surface-requirements`
- target artifact or direction:
  - one-surface recovery test
- success condition:
  - the same five-axis software transfer still passes without the evidence bridge

## BOUNDARY

- invariants:
  - only the single definition-only surface and the same software context packet are allowed
  - no evidence bridge and no original PH-3 basins
- hard no:
  - reintroducing hidden evidence context through narrative explanation
- allowed probes:
  - direct recovery from explicit axis definitions only

## Geometry links

- incoming from:
  - `../../artifact-space/artifact-ph3-five-axis-minimal-surface-qingxu.md`
  - `../../artifact-space/interpretation-ph2-structural-portability-rerun-qingxu.md`
- outgoing to:
  - `validation-ph2-minimal-surface-transfer-we-can-build.md`
  - `validation-ph2-minimal-surface-adversarial-if-you-insist.md`
- neighboring artifacts:
  - `artifact-ph3-five-axis-definition-only-surface-qingxu.md`
  - `../../../artifact-space/artifact-software-architecture-context-packet.md`
- identities involved:
  - `Recovery-Agent`, `Application-Agent`, `Adversarial-Validator`
- why these links matter:
  - the child basin only matters if it cleanly removes one support layer and preserves the same test conditions

## Relation role

- responds to, if any:
  - `../../artifact-space/interpretation-ph2-structural-portability-rerun-qingxu.md`
- relation type: extends
- backlink expected in:
  - `validation-ph2-minimal-surface-transfer-we-can-build.md`

## Context chain followed

- entry artifact:
  - `../../artifact-space/interpretation-ph2-structural-portability-rerun-qingxu.md`
- upstream artifacts read:
  - `artifact-ph3-five-axis-definition-only-surface-qingxu.md`
  - `../../../artifact-space/artifact-software-architecture-context-packet.md`
- neighboring validations / alternatives / counter-proposals read:
  - none
- why this chain was enough:
  - the study is specifically testing whether this thinner chain now remains sufficient

## Tension pressure

- named tension basin:
  - `ph2-minimal-surface-requirements`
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
  - the study only asks whether one explicit five-axis surface is enough for the current software-domain portability pass

## Derivation

- source artifact(s):
  - `artifact-ph3-five-axis-definition-only-surface-qingxu.md`
- source concept(s) / principle(s) / invariant(s):
  - a portability surface should be thinned until the pass breaks
- decision rule:
  - if the pass survives this removal, the evidence bridge is not minimally required
- alternatives considered:
  - keep the evidence bridge
  - thin the surface more aggressively in one step
- chosen proposal because:
  - this gives a clean and interpretable next lower-bound test

## PROPOSAL

- proposed continuation:
  - rerun the same software transfer and adversarial check using only the definition-only surface and the same software context packet
- why this over alternatives:
  - it isolates one removed component cleanly
- expected effect on coherence:
  - should show whether explicit axis definitions alone are enough
- expected effect on returnability:
  - should tighten the lower bound on a viable compressed re-entry surface
- likely implementation paths:
  - one transfer validation
  - one adversarial validation
- likely validation questions:
  - does the pass still hold without the evidence bridge
  - are any axes now too weakly anchored

## Validation state

- positive validation links:
  - `validation-ph2-minimal-surface-transfer-we-can-build.md`
  - `validation-ph2-minimal-surface-adversarial-if-you-insist.md`
- contradictory validation links:
  - none
- current acceptance state: validated
