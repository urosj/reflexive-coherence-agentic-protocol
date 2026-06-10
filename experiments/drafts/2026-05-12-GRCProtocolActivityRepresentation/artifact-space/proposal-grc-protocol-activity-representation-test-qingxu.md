# Proposal: Grc Protocol Activity Representation Test

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Test whether GRC9V3/LGRC9V3-style dynamic graph state can improve agentic protocol coordination and returnability.
**Depends on:** `artifact:artifact-source-surfaces-for-grc-protocol-representation`

## Purpose

Open a bounded experiment comparing the current agentic protocol representation against a possible GRC/LGRC dynamic activity representation.

The question is whether true graph dynamics can improve understanding, coordination, interpretation, navigation, and returnability enough to justify evolving the protocol beyond static artifact relations plus `v0.3` budgets and weights.

## PROPOSAL

- proposed continuation:
  - create a small mapping from one existing protocol basin family into a candidate GRC/LGRC activity representation
  - compare the result against the current protocol surfaces:
    - markdown interpretation
    - `graph.json`
    - `show-budget`
    - artifact-local weights
  - evaluate whether the dynamic representation gives a materially different view of collective activity
- why this over alternatives:
  - a prose-only theory note would not test operational usefulness
  - a direct implementation change would be premature
  - a bounded experiment can expose whether PyGRC adds real returnability or only another representational layer
- expected effect on coherence:
  - if successful, the protocol gains a way to represent activity as evolving coherence rather than only as completed artifact relations
  - if unsuccessful, the current `v0.3` graph/budget model remains the better bounded representation for protocol work
- expected effect on returnability:
  - a later agent should be able to inspect the dynamic surface and understand:
    - which activity paths carried coherence forward
    - where coordination pressure accumulated
    - where interpretation or closure happened
    - which paths became inactive or unresolved
- likely validation questions:
  - does the GRC/LGRC mapping preserve semantic meaning, or does it reduce protocol activity to generic graph motion?
  - does it improve navigation beyond `show-budget` and artifact weights?
  - does it help an agent decide where to re-enter?
  - does it expose coordination dynamics that are not visible in the current protocol graph?

## Candidate Mapping

First-pass mapping hypothesis:

- artifact or basin nodes:
  - possible GRC cells / regions / local coherence carriers
- artifact relations:
  - possible edges or causal routes
- proposal / implementation / validation / interpretation moves:
  - possible event classes or packet emissions
- budget and artifact weight:
  - possible attention/coherence mass inputs, not epistemic truth
- interpretation:
  - possible collapse, settlement, or identity-stabilizing event
- refinement basin:
  - possible topology change or boundary birth

This mapping is only a hypothesis.

The first experiment must test it, not assume it.

## Candidate First Target

The best first target is likely:

- `experiments/2026-04-15-V03DomainFitBudgetProbe`

Reason:

- it already has `v0.3` budgets and artifact weights
- it has multiple child basins
- it includes operator evidence about `show-budget`
- it contains actual coordination, repair, and interpretation history

Alternative target:

- `implementation/basins/2026-04-14-RCBasinsCliV03Shaping`

Reason:

- it has richer implementation-refinement history
- but it may be too large for the first mapping pass

## Validation Plan

Use a focused multi-perspective validation line before implementation:

- Protocol Engineer:
  - can this mapping be implemented without breaking current basin semantics?
- GRC / LGRC Reader:
  - does the proposed mapping fit the actual PyGRC runtime concepts?
- Phenomenology Reader:
  - does the mapping preserve tension, collapse, boundary, reinforcement, and continuation meanings from the Language of Becoming papers?
- UX / Returnability Reviewer:
  - would the resulting surface help a later agent re-enter and navigate?
- Mechanism Design Critic:
  - does the representation risk turning coherence into score, status, or misleading optimization?
- Business / Organizational Value Reviewer:
  - would this representation improve coordination, onboarding, decision memory, or operating clarity enough to justify the added implementation and maintenance cost?

## Success Criteria

This proposal should proceed only if validation supports all of these:

- the mapping is meaningful enough to implement as a bounded prototype
- the first target basin is small enough for a real comparison
- the dynamic representation can be compared against current `v0.3` surfaces
- the result would test returnability or coordination behavior, not just produce a visual artifact
- the result would expose whether the extra representation has practical organizational value, not only theoretical elegance

## Validation state

- implementation links:
- positive validation links:
- `validation-grc-protocol-activity-representation-protocol-fit-protocol-engineer.md`
- `validation-grc-protocol-activity-representation-grc-lgrc-fit-grc-lgrc-reader.md`
- `validation-grc-protocol-activity-representation-phenomenology-fit-phenomenology-reader.md`
- `validation-grc-protocol-activity-representation-returnability-fit-ux-returnability-reviewer.md`
- `validation-grc-protocol-activity-representation-mechanism-risk-mechanism-design-critic.md`
- `validation-grc-protocol-activity-representation-organizational-value-business-organizational-value-reviewer.md`
- contradictory validation links:
- current acceptance state: mixed-positive; awaiting interpretation before implementation
