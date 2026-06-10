# Validation: Acceptance Returnability Fit

**Agent:** UX Returnability Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** UX returnability validation of the BDD Scenario Reviewer's acceptance-gate-design use case.
**Depends on:** `proposal:proposal-acceptance-gate-design-bdd-scenario-reviewer`

## Purpose

Validate whether the acceptance-gate-design proposal improves returnability by making the future LGRC-style sidecar testable through observable BDD scenarios. This matters because the sidecar should not proceed on a vague claim that causal replay is useful; it needs a compact scenario gate that says when the sidecar helps, when existing v0.3 surfaces are better, and when the sidecar must fail.

## VALIDATION

- what was checked:
  - checked whether the proposal defines a concrete returnability problem rather than a general testing preference;
  - checked whether its BDD scenarios compare the sidecar against the existing v0.3 baseline of `graph.json`, `show-budget`, weights, interpretations, validations, and retrospectives;
  - checked whether the proposed pass/fail conditions keep the sidecar read-only, source-backed, compact, and non-authoritative;
  - checked whether the proposal includes both positive utility scenarios and control scenarios where the sidecar should lose or be ignored.
- how it was checked:
  - compared the proposal against the accepted UX gate requirements: long-gap re-entry, repair recovery, closure audit, handoff compression, a `show-budget` wins control, and low-activity/null branch preservation;
  - evaluated whether a future agent could use the scenario outputs to decide if the sidecar improved re-entry without reading the whole basin from scratch;
  - tested the proposal against failure modes already identified by validators: dashboard drift, ranking drift, automatic routing, authority replacement, activity-as-merit, and source-free narrative.
- observed effect on coherence:
  - positive: the proposal gives the scenario set a coherent acceptance boundary instead of letting every agent-owned use case become an unweighted wish list;
  - positive: it makes the sidecar's job explicit as source-backed causal replay, not structural authority or semantic interpretation;
  - positive: it requires cases where the sidecar fails or loses to existing tools, which prevents implementation closure from being driven by novelty;
  - constraint: the gate must not become a second specification layer that duplicates all scenario content; it should define the reusable pass/fail frame and then point to concrete scenario artifacts.
- observed effect on returnability:
  - strong: the gate improves returnability by forcing every accepted scenario to state actor question, v0.3 baseline answer, sidecar answer, causal event sequence, source backlinks, and pass/fail result;
  - strong: it directly answers the future re-entry question "when should I trust the sidecar, and when should I use the existing surfaces instead?";
  - positive: the `show-budget` wins control is especially important because it protects first-pass attention navigation from being replaced by replay;
  - conditional: it only improves returnability if scenario outputs remain compact enough to reduce reading, not become another long document set to inspect.
- observed fit or mismatch:
  - fit: accept as a required BDD meta-scenario / acceptance gate for the scenario set;
  - fit: do not merge it into long-gap re-entry, drift recovery, or handoff, because it tests whether those scenarios are valid rather than expressing the same actor problem;
  - fit: treat the `show-budget` wins and null/low-activity preservation cases as required controls attached to the gate;
  - mismatch to avoid: do not treat this as the main proof that the sidecar is useful; it authorizes scenario testing, not sidecar implementation by itself.
- returnability result: accepted as required BDD meta-scenario and control gate
- validation polarity: positive-with-constraints
- verdict:
  - The acceptance-gate-design use case should become an accepted BDD meta-scenario.
  - It should not be rejected and should not be merged into a primary positive scenario.
  - It should govern the concrete scenario set by requiring observable outputs, source backlinks, baseline comparison, control cases, and explicit failure conditions.
  - Consensus recommendation: accept it as the cross-scenario acceptance frame. Implementation should remain blocked until the final scenario artifact uses this gate to define at least the primary positive scenarios plus the `show-budget` wins and low-activity/null preservation controls.
