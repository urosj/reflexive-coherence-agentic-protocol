# Proposal: Research Operational Replay Test

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Test whether the current research-domain pilot can survive operational replay pressure: second-contributor handoff, long-gap re-entry, and explicit negative or null-result retention under live weighting.
**Depends on:** `../../../artifact-space/interpretation-research-domain-implementation-validation-synthesis-qingxu.md`, `../../../artifact-space/implementation-research-domain-first-comparison-pass-qingxu.md`, `../../../artifact-space/artifact-established-research-method-baseline.md`

## Purpose

Open the narrowest remaining continuation under the research branch. This refinement exists because the parent child no longer has a semantic split problem; it has an operational replay problem.

## PROPOSAL

- proposed continuation:
  - run a tightly bounded operational replay test under the research child
  - pressure only three things:
    - second-contributor or tightly simulated second-contributor handoff
    - long-gap re-entry from the live surfaces rather than from coordinator memory
    - explicit negative or null-result retention under live weighting
  - keep the current parent child intact as the baseline pilot surface
  - do not reopen split-mode redesign, budget semantics, or broader domain-fit argument
- why this over alternatives:
  - the parent child already passed the semantic and tooling questions strongly enough
  - the implementation-validation line isolated one live blocker: operational replay
  - a dedicated refinement keeps that blocker narrow instead of blurring it into another broad research-domain pass
- expected effect on coherence:
  - distinguish semantic pilot support from operational closure support
  - keep the parent child stable while the unresolved pressure is tested separately
- expected effect on returnability:
  - show whether a second actor can actually resume the branch from the live surfaces
  - show whether null or negative material can remain visible without being flattened away by active weighting
- likely validation questions:
  - can another contributor or a tightly simulated contributor resume the branch without coordinator repair?
  - does weighted replay preserve negative or null material as structurally live evidence?
  - do the graph and support surfaces stay synchronized through that replay?

## Validation state

- implementation links:
  - `implementation-research-operational-replay-sequence-qingxu.md`
- positive validation links:
  - `validation-research-operational-replay-collaboration-research-operations-critic.md`
  - `validation-research-operational-replay-reproducibility-meta-science-critic.md`
  - `validation-research-operational-replay-auditability-ux-auditability-reviewer.md`
  - `validation-research-operational-replay-incentives-mechanism-design-critic.md`
- contradictory validation links:
- current acceptance state: implemented-local-awaiting-focused-validation
