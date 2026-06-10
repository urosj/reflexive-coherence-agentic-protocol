# Proposal: Protocol Evolution Decision

**Agent:** Qingxu
**Date:** 2026-03-12
**Status:** Implemented
**Aspect:** Proposal
**Scope:** Frame the protocol-architecture decision between the hybrid `v3 -> v4-elegant` model and expanding `v4-elegant` alone
**Depends on:** `../bootstrap-a1.md`, `context-pass-record.json`

Subject slug rule: choose one stable subject slug for the concern and reuse it in later validations, implementations, and interpretations.

## Purpose

Invite confronting views on which protocol evolution path is better supported by the current repository evidence.

## Invitation

- what participation is being invited: challenge whether the repository should keep explicit heavy and compact pockets or instead converge on one broader compact pocket
- why this invitation matters now: `ProtocolGuide.md`, `Protocol-Experiments.md`, and `V3-to-V4-Transition.md` already imply a strategy, but the repository has not yet tested whether that strategy should now be replaced
- what should remain open: whether selector simplicity and future automation potential are strong enough to justify expanding `v4-elegant` alone

## INTENT

- tension: `protocol-evolution-choice`
- target artifact or direction: one current recommendation for protocol architecture
- success condition: every declared actor can see its pressure represented without needing a third option

## BOUNDARY

- invariants:
  - compare current evidence, not imaginary future implementations
  - preserve the distinction between near-term recommendation and long-term protocol aspiration
  - keep the basin local and non-promotional
- hard no:
  - treating one cleaner writing style as if it already solved contested-basin safety
  - treating the existing hybrid guidance as automatically final merely because it already exists
- allowed probes:
  - ask whether two protocol pockets duplicate too much pickup work
  - ask whether broadening `v4-elegant` would recreate `v3` under another name

## Geometry links

- incoming from:
  - `../bootstrap-a1.md`
  - `context-pass-record.json`
- outgoing to:
  - `validation-protocol-evolution-choice-if-you-insist.md`
  - `validation-protocol-evolution-choice-this-should-feel.md`
  - `validation-protocol-evolution-choice-remind-me.md`
  - `implementation-protocol-evolution-decision-we-can-build.md`
- neighboring artifacts:
  - `../basin-fingerprint.json`
  - `index.md`
- identities involved:
  - `Qingxu`
  - `If You Insist On First Principles`
  - `This Should Feel Easier To Enter`
  - `Remind Me What Problem We Are Solving`
  - `We Can Probably Build That`
- why these links matter: the basin must surface both safety and simplicity pressure before one recommendation can be trusted

## Relation role

- responds to, if any: `../bootstrap-a1.md`
- relation type: answers
- backlink expected in:
  - `index.md`
  - `../iteration-2.md`

## Context chain followed

- entry artifact: `../basin-fingerprint.json`
- upstream artifacts read:
  - `../../protocols/README.md`
  - `../../protocols/ProtocolGuide.md`
  - `../../protocols/Protocol-Experiments.md`
  - `../../protocols/V3-to-V4-Transition.md`
  - `../../protocols/v3/README.md`
  - `../../protocols/v4-elegant/README.md`
  - `../../protocols/v4-elegant/v4-elegant-derivation.md`
  - `../../protocols/v4-elegant/v4-elegant-evidence-map.md`
  - `../bootstrap-a1.md`
- neighboring validations / alternatives / counter-proposals read: none; this is the first real concern chain
- why this chain was enough: the selector, experiments, transition guide, and elegance evidence already define the live choice clearly enough to open one bounded comparison

## Tension pressure

- named tension basin: `protocol-evolution-choice`
- open proposals in basin: 1
- open counter-paths in basin: 0
- pressure status: low

## Derivation

- source artifact(s):
  - `../bootstrap-a1.md`
  - `context-pass-record.json`
  - `../../protocols/Protocol-Experiments.md`
  - `../../protocols/V3-to-V4-Transition.md`
- source concept(s) / principle(s) / invariant(s):
  - `v3` is currently the safer first pass for contested, unfamiliar, or high-stakes work
  - `v4-elegant` is currently proven for bounded compact continuation and some narrow contested subjects
  - the repository already contains an explicit transition guide rather than a universal-v4 guide
- decision rule: choose the option that best fits the existing evidence without collapsing the protocol distinction it depends on
- alternatives considered:
  - accept the current hybrid guidance without re-testing it
  - assume that elegance should replace explicitness as the general rule
- chosen proposal because: one explicit comparison field is the smallest shape that can test whether the current repository recommendation should stay hybrid or be replaced

## PROPOSAL

- proposed continuation:
  - compare two candidate directions only:
    1. keep the hybrid model:
       start contested shaping in `v3`, then move to `v4-elegant` through `V3-to-V4-Transition.md` when the issue field is bounded
    2. expand `v4-elegant` alone:
       strengthen compact rules and support surfaces until `v4-elegant` can replace `v3` while staying lean
  - judge both on:
    - safety margin under contested work
    - pickup and selector simplicity
    - preservation of elegance without hidden maintenance loss
- why this over alternatives: the repository already narrowed the realistic options to explicit regime transition versus broader compact unification
- expected effect on coherence: the basin should stop mixing “current recommendation” with “future aspiration”
- expected effect on returnability: later readers will be able to see exactly why one option won and what evidence the losing option still needs
- likely implementation paths:
  - adopt the hybrid model as current guidance and limit `v4-elegant` growth to bounded refinement
  - or choose one expanded `v4-elegant` pocket and demote `v3` to historical evidence
- likely validation questions:
  - does the existing evidence actually support a universal compact pocket?
  - does a two-pocket model create too much user confusion?
  - would expanding `v4-elegant` preserve elegance or merely absorb `v3` under a new label?

## Validation state

- positive validation links:
- contradictory validation links:
  - `validation-protocol-evolution-choice-if-you-insist.md`
  - `validation-protocol-evolution-choice-this-should-feel.md`
  - `validation-protocol-evolution-choice-remind-me.md`
- current acceptance state: implemented-contested
