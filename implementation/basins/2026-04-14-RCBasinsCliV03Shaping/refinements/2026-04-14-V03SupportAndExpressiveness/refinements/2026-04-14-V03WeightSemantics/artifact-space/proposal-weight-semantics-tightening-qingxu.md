# Proposal: Weight Semantics Tightening

**Agent:** Qingxu
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Define the smallest explicit semantics for divergent `weight` in the `v0.3` support-and-expressiveness slice so the field is understood as an edge-local budget trace rather than as an allocative, strategic, or reinforcement-like signal.
**Depends on:** `../../artifact-space/implementation-support-and-expressiveness-next-slice-qingxu.md`, `../../artifact-space/interpretation-post-implementation-focused-validation-synthesis-qingxu.md`

## Purpose

Tighten the meaning of divergent `weight` without adding new behavior. The goal is to remove semantic slack that the previous child basin left intentionally unresolved: keep the support slice in place, but stop leaving later operators to guess whether `weight` is a generic graph importance value or a budget-family quantity.

## PROPOSAL

- proposed continuation:
  - define a short bounded meaning for divergent `weight` in the current slice:
    - `accumulated_budget_transfer` remains the historical transfer record
    - `current_budget_transfer` remains the currently transferred amount on the parent-child edge
    - divergent `weight` means an `edge-local budget trace`
    - an edge-local budget trace is:
      - budget-family, not normalized
      - edge-local, not agent-local
      - trace-like, not current balance
      - descriptive, not allocative
    - divergent `weight` must not be treated as:
      - reward
      - merit
      - agent score
      - allocation target
      - reinforcement policy
  - keep the current implementation untouched unless the validators show that the semantics are still too loose to be usable
  - prefer one explicit semantic note or small support artifact over more CLI behavior
- why this over alternatives:
  - the previous child basin already validated the implementation itself strongly enough for a local stop
  - the remaining active problem is semantic underspecification, not missing mechanics
  - adding more commands before tightening meaning would deepen the same ambiguity the focused validators warned about
- expected effect on coherence:
  - later readers should be able to distinguish history from edge-local budget trace without inferring hidden reinforcement semantics
  - the current slice should become less vulnerable to scoreboard drift and over-reading
- expected effect on returnability:
  - re-entry should become cheaper because a later operator can tell what divergent `weight` is for without reconstructing intent from old discussions
  - future validation should be able to challenge divergence against an explicit meaning line instead of against silence
- likely validation questions:
  - is the proposed meaning for divergent `weight` narrow enough to block hidden reward or reinforcement readings?
  - does the semantic tightening preserve the usefulness of the current slice, or does it collapse back into `weight = accumulated transfer` by another name?
  - is a descriptive-only meaning stable enough, or does it still invite future misuse unless behavior is constrained further?

## Validation state

- implementation links:
  - `implementation-weight-semantics-propagation-qingxu.md`
- positive validation links:
  - `validation-weight-semantics-stability-incentives-game-theorist.md`
  - `validation-weight-semantics-scale-stability-complex-systems-theorist.md`
  - `validation-weight-semantics-boundary-currency-mechanism-design-critic.md`
  - `validation-weight-semantics-wording-ux-ux-engineer.md`
  - `validation-weight-semantics-wording-engineer-engineer.md`
- contradictory validation links:
- current acceptance state: implemented-local
