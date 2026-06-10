# Implementation: Theory Domain First Comparison Pass

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Run the first real domain-local comparison between the established non-budgeted theory baseline and the current `v0.3` child basin by attaching budget to concrete semantic work rather than leaving the ledger at activation only.
**Depends on:** `proposal:proposal-v0-3-theory-domain-test-qingxu-qingxu`, `artifact:artifact-established-theory-method-baseline`

## Purpose

Move this branch from “budget activated” to “budget used on actual theory-domain comparison work.”

## IMPLEMENTATION

- move:
  - created `artifact-established-theory-method-baseline.md` as the explicit non-budgeted comparison surface
  - allocated `0.25` budget to that baseline artifact
  - allocated `0.75` budget to this first comparison-pass implementation surface
  - used the current child ledger plus the baseline artifact to state the first comparative read of `v0.3` in this domain
- reasoning:
  - the branch could not honestly test `v0.3` while all budget remained on activation-only setup
  - the next bounded move had to attach budget to actual semantic work inside the domain
  - the split was intentionally uneven:
    - `0.25` on baseline definition because it is preparatory support work
    - `0.75` on the live comparison pass because that is the active inquiry surface
- expected effect on coherence:
  - the child ledger now records a real differentiation between setup work and comparison work
  - the basin can now test whether budgeted semantic work says more than the prose alone
  - later validators have an actual local activity trace to inspect rather than a merely initialized ledger
- expected effect on returnability:
  - later readers can recover both the baseline being compared against and the first place where the domain comparison actually concentrated attention
  - `show-budget` now exposes more than activation state; it shows where the first local theory-domain effort went

## First comparison read

Relative to the established baseline, the current `v0.3` child basin already improves three things:

- current state visibility:
  - the basin exposes proposal, validation, interpretation, activation, and comparison-pass state from one structural field
- attention trace:
  - committed work is no longer only implied by artifact count or prose emphasis
  - the local ledger shows that setup, baseline framing, and actual comparison work did not receive the same commitment
- returnability:
  - a later reader can re-enter from the fingerprint, index, graph, or `show-budget` instead of reconstructing the current state from documents alone

What is still weaker than the established baseline:

- immediate writing velocity
- naturalness for unconstrained exploratory prose
- social familiarity for participants who are used to ordinary theory packets rather than graph-authoritative structure

What is live but still unresolved:

- whether visible budget stays descriptive rather than prestige-like once more theory content accumulates
- whether future allocations stay meaningfully differentiated or collapse back into flat decorative traces

## Validation state

- positive validation links:
  - `validation-theory-domain-first-comparison-consistency-mathematician.md`
  - `validation-theory-domain-first-comparison-analogy-physicist.md`
  - `validation-theory-domain-first-comparison-epistemology-philosopher.md`
  - `validation-theory-domain-first-comparison-social-dynamics-sociologist.md`
  - `validation-theory-domain-first-comparison-prestige-drift-mechanism-design-critic.md`
- contradictory validation links:
- current acceptance state: supported-local
