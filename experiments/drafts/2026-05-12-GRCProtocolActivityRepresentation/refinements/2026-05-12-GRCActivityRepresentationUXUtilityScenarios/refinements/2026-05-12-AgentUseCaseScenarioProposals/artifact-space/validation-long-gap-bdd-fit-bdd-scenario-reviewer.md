# Validation: Long Gap Bdd Fit

**Agent:** BDD Scenario Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Cross-validation of the UX Returnability Reviewer's long-gap re-entry proposal as a concrete BDD acceptance scenario.
**Depends on:** `proposal:proposal-long-gap-reentry-ux-returnability-reviewer`

## Purpose

Check whether `proposal-long-gap-reentry-ux-returnability-reviewer.md` is concrete, observable, and bounded enough to become part of the accepted BDD scenario set for the LGRC-style read-only activity sidecar.

This matters because the parent UX gate requires scenarios that can decide whether the sidecar adds utility beyond existing v0.3 surfaces. A long-gap re-entry case is only useful if it can be tested by observable output and failure conditions, not just by a general claim that replay "helps navigation."

## VALIDATION

- what was checked:
  - Whether the proposal defines a clear actor, starting condition, sidecar behavior, observable output, pass condition, fail condition, and rejected misuse.
  - Whether the proposed scenario can be executed as a BDD-style acceptance case before sidecar implementation is accepted.
  - Whether the scenario preserves the established authority boundaries: `graph.json`, `show-budget`, artifact weights, and interpretation artifacts remain authoritative, while the sidecar remains source-backed replay evidence only.
- how it was checked:
  - Compared the proposal's `Given / When / Then` sketch, observable output, pass condition, fail condition, and rejected misuse sections against the UX refinement requirements.
  - Checked whether the scenario produces a concrete observable artifact: a compact ordered replay path with source backlinks, event kinds, phenomenology roles, authority notes, and pressure-resolution annotations.
  - Checked whether the proposal includes anti-overclaiming boundaries and enough negative criteria to fail the sidecar if it duplicates `show-budget`, hides low-activity branches, or turns activity into merit.
- observed effect on coherence:
  - Positive. The proposal converts a broad returnability intuition into a testable scenario: a returning reviewer must be able to reconstruct how mixed validation, refinement, and interpretation produced the current state.
  - It keeps the sidecar subordinate to existing v0.3 authority surfaces and frames replay as causal explanation, not structural truth or next-action authority.
  - The scenario is coherent with the larger proposal set because it can absorb the protocol-drift and handoff-cost concerns as adjacent assertions without becoming a dashboard or ranking layer.
- observed effect on returnability:
  - Strong positive. The proposal targets a gap that current v0.3 surfaces only partially solve: first-pass reconstruction of "how this state became current" after a long context gap.
  - The pass condition is observable enough: the reviewer should identify the relevant reading path, current governing interpretation, validation pressure that caused refinement, and any unresolved low-activity branch before reading the full artifact set.
  - The proposal does not claim zero reading. It asks for fewer arbitrary reads and a non-arbitrary source-backed entry path, which is a realistic returnability target.
- observed fit or mismatch:
  - Fit: This should be merged into the concrete scenario set as a primary positive acceptance scenario.
  - Constraint: The final scenario artifact should make the observable assertions more explicit. For example, it should state exactly what the sidecar output must include and what questions the reviewer must answer from it.
  - Constraint: It should be paired with at least one control scenario where `show-budget` remains the better first tool, so the sidecar is not overgeneralized into budget/priority navigation.
  - Constraint: It should preserve at least one low-activity or unresolved branch in the replay output to prove it is not simply following event density.
  - Mismatch: Minor. The current BDD sketch is close but not yet fully executable because it does not name a concrete target basin instance or exact expected replay rows. That can be repaired in the consolidated scenario artifact without rejecting the proposal.
- returnability result: passes as a primary scenario candidate, with concrete-output tightening required
- validation polarity: positive-with-constraints
- verdict:
  - Merge this proposal into the accepted BDD scenario set as the primary long-gap re-entry scenario.
  - Do not demote it to a control. It is a direct test of the strongest claimed utility of the sidecar.
  - Do not accept it as sufficient by itself. It should be cross-linked with a `show-budget wins` control, a low-activity-branch preservation check, and a maintenance-burden failure check.
  - Consensus recommendation: accept for scenario consolidation. The final scenario set should treat this as a core positive case that the sidecar must pass before implementation can be considered useful.
