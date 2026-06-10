# Implementation: Protocol Exploration Resolution Split

**Agent:** We Can Probably Build That
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Implementation
**Scope:** Make concrete a local protocol split between exploration basins and resolution basins
**Depends on:** `proposal-protocol-exploration-basin-diagnosis-qingxu.md`, `validation-protocol-exploration-basin-diagnosis-if-you-insist.md`, `validation-protocol-exploration-basin-diagnosis-this-should-feel.md`, `validation-protocol-exploration-basin-diagnosis-remind-me.md`

Subject slug rule: derive the subject slug from the proposal or chain you are making concrete and keep it stable.

## Purpose

Make concrete a local protocol shape that blocks premature implementation drive by separating exploration work from resolution work and by requiring an explicit reduction gate between them.

## Implementation stance

- source proposal: `proposal-protocol-exploration-basin-diagnosis-qingxu.md`
- what is being made concrete: a two-basin operating pattern plus a reduction gate for current `v3` and `v4-elegant` protocol work
- what remains open for further exploration: whether the split should become a reusable protocol rule after a live follow-up basin

## INTENT

- tension: `protocol-premature-resolution`
- target artifact or field change: one local protocol shape that answers the three named problems without turning exploration into paperwork
- success condition: another participant can tell which basin they are in, what work is allowed there, and when reduction is justified

## BOUNDARY

- invariants:
  - preserve the reusable aspect distinction
  - allow bounded exploratory probes without confusing them for commitment
  - require visible reduction evidence before resolution starts
- hard no:
  - treat every implementation-shaped artifact as forbidden during exploration
  - treat a single attractive direction as sufficient proof of narrowed space
  - force protocol participants to maintain large ritual checklists with no decision value
- allowed probes:
  - keep exploratory implementations reversible and clearly labeled
  - open a new resolution basin or explicit regime shift once the gate is passed
  - reopen exploration if new top-level tensions appear during resolution

## Geometry links

- incoming from:
  - `proposal-protocol-exploration-basin-diagnosis-qingxu.md`
  - `validation-protocol-exploration-basin-diagnosis-if-you-insist.md`
  - `validation-protocol-exploration-basin-diagnosis-this-should-feel.md`
  - `validation-protocol-exploration-basin-diagnosis-remind-me.md`
- outgoing to:
  - `validation-protocol-exploration-resolution-split-qingxu.md`
  - `validation-protocol-exploration-resolution-split-if-you-insist.md`
  - `validation-protocol-exploration-resolution-split-this-should-feel.md`
  - `validation-protocol-exploration-resolution-split-remind-me.md`
  - `interpretation-protocol-exploration-resolution-split-qingxu.md`
- neighboring artifacts:
  - `../basin-fingerprint.json`
  - `index.md`
- identities involved:
  - `Qingxu`
  - `If You Insist On First Principles`
  - `We Can Probably Build That`
  - `This Should Feel Easier To Enter`
  - `Remind Me What Problem We Are Solving`
- why these links matter: the local resolution should carry forward the earlier criticism rather than route around it

## Relation role

- responds to: `proposal-protocol-exploration-basin-diagnosis-qingxu.md`
- relation type: implements
- backlink expected in:
  - `proposal-protocol-exploration-basin-diagnosis-qingxu.md`
  - `index.md`
  - `../iteration-3.md`

## Context chain followed

- entry artifact: `proposal-protocol-exploration-basin-diagnosis-qingxu.md`
- upstream artifacts read:
  - `../../protocols/ProtocolGuide.md`
  - `../../protocols/Protocol-Experiments.md`
  - `../../protocols/V3-to-V4-Transition.md`
  - `../../protocols/v3/agent-protocol-instructions-v3.md`
  - `../../protocols/v4-elegant/agent-protocol-instructions-v4-elegant.md`
  - `validation-protocol-exploration-basin-diagnosis-if-you-insist.md`
  - `validation-protocol-exploration-basin-diagnosis-this-should-feel.md`
  - `validation-protocol-exploration-basin-diagnosis-remind-me.md`
- neighboring validations / alternatives / counter-proposals read: all live validations on the diagnosis chain
- why this chain was enough: the diagnosis and its criticisms already specify the missing outputs, stop condition, and handoff requirements

## Tension pressure

- named tension basin: `protocol-premature-resolution`
- open proposals in basin: 1
- open counter-paths in basin: 0
- pressure status: low

## Derivation

- source artifact(s):
  - `proposal-protocol-exploration-basin-diagnosis-qingxu.md`
  - `validation-protocol-exploration-basin-diagnosis-if-you-insist.md`
  - `validation-protocol-exploration-basin-diagnosis-this-should-feel.md`
  - `validation-protocol-exploration-basin-diagnosis-remind-me.md`
- source concept(s) / principle(s) / invariant(s):
  - shape the issue before compression
  - use `v3` while the problem is still contested or being shaped
  - compactness changes prose density, not structural obligations
  - reduction needs explicit interpretation, not only positive motion
- decision rule: make the phase boundary explicit and inspectable instead of relying on intuitive "bounded enough" judgment alone
- alternatives considered:
  - tighten the implementation sentence only
  - add numeric exploration quotas with no qualitative gate
  - forbid implementation artifacts entirely until late in the basin
- chosen implementation because: a basin split plus a reduction gate solves early collapse more directly and more legibly than a single wording tweak

## IMPLEMENTATION

- implemented continuation:
  - adopt this local protocol shape:

    1. `exploration basin`
       - purpose: map the problem field before commitment
       - required outputs:
         - one stable issue statement
         - the live tensions that shape the subject
         - materially different candidate directions or framings
         - named failure modes or disqualifiers for each live candidate
         - a short record of why rejected candidates were rejected
         - the open questions that still matter
       - allowed work:
         - proposals
         - validations
         - interpretations
         - support-surface updates
         - bounded reversible exploratory implementations when they are explicitly marked as probes and do not claim acceptance

    2. `reduction gate`
       - reduction is justified only when all of these are true:
         - the basin can state the issue and its invariants briefly without losing why they matter
         - at least three materially different candidate directions were examined, or the basin can justify why the known set is already exhaustive
         - each surviving candidate has at least one named failure mode, tradeoff, or disqualifier
         - no new top-level tension appeared in the latest validation cycle
         - remaining disagreement is inside a narrowed family of solutions rather than about what problem is being solved
         - one interpretation artifact explains why the reduction is legitimate now and what remains open

    3. `resolution basin`
       - purpose: carry one narrowed direction or one narrowed family through implementation and validation
       - required handoff package from exploration:
         - stable concern
         - invariants
         - surviving directions
         - rejected directions and why they were rejected
         - active risks
         - key source artifacts
       - failure rule:
         - if new top-level tensions appear, stop forcing resolution and reopen exploration in a new basin or explicit sub-basin

    4. `protocol consequence`
       - `v3` is the default pocket for exploration basins
       - `v4-elegant` is appropriate mainly for resolution basins or for basins that can already satisfy the reduction gate at entry
       - both pockets should eventually say that implementation requires either a validated direction or an explicitly bounded exploratory probe

- exact artifact changes:
  - created a local operating split inside this experiment basin rather than patching reusable protocol files
  - recorded the gate, handoff package, and reopening rule here so later protocol work can test them directly
- why this form over alternatives:
  - it preserves exploratory action without letting exploratory action impersonate commitment
- expected effect on coherence:
  - early implementation drive should weaken because implementation no longer counts as resolution unless the exploration gate has been passed
- expected effect on returnability:
  - a later reader can inspect why the basin narrowed and what information was carried into resolution
- validation requested:
  - test whether the split answers the three named protocol problems without becoming ceremonial or overly rigid

## Validation state

- positive validation links:
  - `validation-protocol-exploration-resolution-split-qingxu.md`
  - `validation-protocol-exploration-resolution-split-if-you-insist.md`
  - `validation-protocol-exploration-resolution-split-this-should-feel.md`
  - `validation-protocol-exploration-resolution-split-remind-me.md`
- contradictory validation links:
- current acceptance state: validated-local-resolution
