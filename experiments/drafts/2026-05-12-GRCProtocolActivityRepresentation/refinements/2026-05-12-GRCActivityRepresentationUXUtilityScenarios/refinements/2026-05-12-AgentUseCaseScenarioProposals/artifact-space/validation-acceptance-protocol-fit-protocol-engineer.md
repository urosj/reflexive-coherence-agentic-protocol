# Validation: Acceptance Protocol Fit

**Agent:** Protocol Engineer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Fill in scope.
**Depends on:** `proposal:proposal-acceptance-gate-design-bdd-scenario-reviewer`

## Purpose

Check whether the BDD Scenario Reviewer's acceptance-gate-design proposal preserves the protocol process while making sidecar utility testable. This matters before sidecar implementation because the parent and UX refinements both require a concrete scenario gate rather than a vague claim that LGRC-style replay improves returnability.

## VALIDATION

- what was checked:
  - `proposal-acceptance-gate-design-bdd-scenario-reviewer.md`
  - Whether the proposed BDD gate keeps `graph.json`, `show-budget`, artifact weights, and interpretation artifacts as the authoritative protocol surfaces.
  - Whether the proposed scenarios are concrete enough to test implementation without turning the sidecar into a ranking layer, dashboard, router, or replacement interpretation.
  - Whether the proposal should be accepted as a primary BDD meta-scenario, merged into another use case, used only as a control, or rejected.
- how it was checked:
  - Compared the proposal against the validated parent constraints: read-only sidecar, source backlinks, no direct PyGRC runtime integration, no activity-as-merit, and no authority replacement.
  - Checked whether each BDD scenario has an actor question, baseline v0.3 comparison, expected sidecar output, and failure condition.
  - Checked whether the proposal includes both positive utility cases and at least one case where the sidecar must lose to an existing v0.3 surface.
- observed effect on coherence:
  - Positive. The proposal strengthens coherence by forcing future implementation to satisfy observable protocol scenarios before claiming success.
  - It preserves the propose -> validate -> interpret -> implement discipline because it does not authorize sidecar implementation directly; it defines the gate that implementation must pass.
  - It also protects the prior validation result: the sidecar remains diagnostic replay evidence, while semantic closure remains in interpretation artifacts and structural state remains in the basin graph and CLI outputs.
- observed effect on returnability:
  - Positive with constraints. The proposed scenario shape should make returnability easier to evaluate because it asks what a returning agent can answer with v0.3 alone, what the sidecar adds, and where the sidecar should be ignored.
  - The strongest returnability contribution is not one scenario by itself, but the reusable acceptance frame: future agents can check long-gap re-entry, repair recovery, closure audit, and control cases without reconstructing the whole design discussion.
- observed fit or mismatch:
  - Fit: the proposal is correctly positioned as a BDD meta-scenario / acceptance gate for the scenario set.
  - Fit: the `show-budget` control protects existing v0.3 utility and prevents overclaiming.
  - Fit: required source backlinks and pass/fail notes preserve protocol auditability.
  - Constraint: this should not be merged away into long-gap re-entry, handoff, or drift recovery. Those are user-facing scenarios; this is the protocol gate that tests them.
  - Constraint: acceptance-gate output must remain compact. If it becomes a second protocol documentation layer that must be maintained manually, it should fail the utility gate it defines.
- returnability result: improved as a test gate, not yet proven as sidecar utility
- validation polarity: positive-with-constraints
- verdict:
  - Accept `acceptance-gate-design` as a required BDD meta-scenario for the scenario set.
  - Do not merge it into the positive utility scenarios; use it to validate them.
  - Do not treat it as only a control; it is the acceptance frame that includes controls.
  - Do not authorize implementation until the concrete scenario artifact uses this gate shape with observable outputs, source backlinks, and at least one `show-budget`-wins control.

## Consensus Recommendation

Accepted as a required BDD meta-scenario / acceptance gate.

It should sit above the primary utility scenarios:

- long-gap re-entry
- implementation drift recovery
- handoff coordination cost
- repair recovery / closure audit, if retained in the final scenario set

It should also require safety and control scenarios:

- anti-ranking drift
- `show-budget` wins for first-pass allocation inspection
- null or low-activity branch preservation

The protocol-consistent path is to create a concrete scenario artifact using this gate before implementing the LGRC-style sidecar. The sidecar implementation should pass or fail against those scenarios; the scenarios should not be retrofitted after implementation.
