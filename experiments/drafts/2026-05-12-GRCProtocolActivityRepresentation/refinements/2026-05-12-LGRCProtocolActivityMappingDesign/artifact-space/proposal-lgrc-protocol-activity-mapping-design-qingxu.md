# Proposal: Lgrc Protocol Activity Mapping Design

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Proposed for validation
**Aspect:** Proposal
**Scope:** Refine the parent experiment into an executable, read-only LGRC-style protocol-activity mapping design before implementation.
**Depends on:** Parent validation synthesis and parent validation round; see "Parent basis" below.

## Purpose

This proposal resolves the parent basin's mixed validation signals by specifying the minimum design needed before a PyGRC/LGRC-side implementation is justified. It asks validators to decide whether this mapping is sufficient, needs redesign, or should be abandoned in favor of the existing v0.3 surfaces.

## Parent basis

This refinement depends on:

- `../../artifact-space/interpretation-grc-protocol-activity-representation-validation-synthesis-qingxu.md`
- `../../artifact-space/validation-grc-protocol-activity-representation-protocol-fit-protocol-engineer.md`
- `../../artifact-space/validation-grc-protocol-activity-representation-grc-lgrc-fit-grc-lgrc-reader.md`
- `../../artifact-space/validation-grc-protocol-activity-representation-phenomenology-fit-phenomenology-reader.md`
- `../../artifact-space/validation-grc-protocol-activity-representation-returnability-fit-ux-returnability-reviewer.md`
- `../../artifact-space/validation-grc-protocol-activity-representation-mechanism-risk-mechanism-design-critic.md`
- `../../artifact-space/validation-grc-protocol-activity-representation-organizational-value-business-organizational-value-reviewer.md`

## PROPOSAL

- proposed continuation:
  - use `experiments/2026-04-15-V03DomainFitBudgetProbe` as the first source basin for a read-only dynamic replay;
  - create a sidecar artifact in this refinement basin, not in the source experiment and not in the external PyGRC repository;
  - model the source activity as an LGRC9V3-style causal-history trace, with GRC9V3 used only as a baseline vocabulary guardrail;
  - treat the sidecar as diagnostic replay evidence, never as structural authority.
- why this over alternatives:
  - the parent validators converged on "how did this state become current?" as the distinct question not already answered by `show-budget`;
  - LGRC9V3 has the better shape for ordered local events, causal routes, topology changes, and replay;
  - direct PyGRC runtime integration would be premature because the semantic lowering rules are not yet validated;
  - static-only continuation would miss the specific dynamic-coordination hypothesis the parent basin was created to test.
- expected effect on coherence:
  - makes the dynamic representation subordinate to existing protocol authority surfaces;
  - blocks drift between protocol budget and LGRC packet budget by allowing only source-backed diagnostic hints;
  - requires explicit negative controls so activity does not get mistaken for reinforcement or importance.
- expected effect on returnability:
  - should let a later agent reconstruct the main activity path, repair path, and closure path with fewer arbitrary file reads;
  - should show which branch or pressure to inspect first without claiming global value or consensus;
  - should make retained inactive/null branches visible rather than silently pruning them.
- likely validation questions:
  - Does the schema preserve protocol authority and avoid making dynamic mass into merit?
  - Does the sidecar answer re-entry questions that current v0.3 surfaces do not answer as directly?
  - Does the vocabulary distinguish reinforcement, repair, premature closure, compatible continuation, and inactive retained branches?
  - Are the stop conditions strong enough to reject the approach if it becomes maintenance overhead?

## Proposed sidecar schema

Each dynamic event should include:

- `event_id`: local unique id in the sidecar.
- `event_order`: replay order chosen from source artifacts and iteration chronology.
- `source_path`: project-relative path to the source artifact, support surface, or iteration note.
- `source_node_id`: graph node id when available.
- `move_kind`: one of `proposal`, `validation`, `interpretation`, `implementation`, `retrospective`, `repair`, `refinement_opened`, `budget_transfer`, `weight_update`, `normalization`, `closure`, `null_result`, or `operator_observation`.
- `phenomenology_role`: one of `tension`, `boundary_test`, `bounded_probe`, `repair`, `interpretive_commitment`, `reinforcement`, `expansion`, `compatible_continuation`, `inactive_retained`, or `premature_closure_risk`.
- `source_ref`: source basin/artifact node when the event originates from a node.
- `target_ref`: target basin/artifact node when the event changes or points to another node.
- `route`: optional local path or causal route label.
- `budget_hint`: optional diagnostic value copied from v0.3 budget surfaces; never a truth, merit, or reward value.
- `weight_hint`: optional diagnostic value copied from artifact-weight surfaces; never a cross-basin ranking.
- `phenomenology_rationale`: short source-backed reason for the selected phenomenological role.
- `closure_annotation`: optional explanation of what was interpreted, closed, deferred, or left open.
- `topology_annotation`: optional note when a child basin, refinement relation, or structural boundary changes.
- `authority_note`: short statement of which protocol surface remains authoritative for this event.

## Comparison rubric

The sidecar design passes only if a later agent can use it to answer these questions better than by reading the current v0.3 surfaces alone:

- Which branch should be inspected first, and why?
- Which activity path carried comparison to interpretation or closure?
- Which repair, null result, or unresolved pressure would be easy to miss from `show-budget` alone?
- What did the dynamic layer add that `graph.json`, artifact weights, budget transfers, and interpretation artifacts did not already expose?

The comparison must include at least two negative controls:

- one graph-active path that is not reinforcement;
- one closure or near-closure event that is not healthy interpretive commitment.

## Stop conditions

The implementation should not proceed if validation concludes that:

- source backlinks cannot be preserved compactly;
- the sidecar requires more reading than the current v0.3 stack;
- dynamic quantities invite ranking, reward, consensus, or merit interpretations;
- low-activity but semantically important branches disappear;
- the proposed output cannot answer the re-entry questions above with bounded maintenance cost.

## Validation state

- implementation links:
- positive validation links:
- `validation-lgrc-mapping-design-protocol-fit-protocol-engineer.md`
- `validation-lgrc-mapping-design-grc-lgrc-fit-grc-lgrc-reader.md`
- `validation-lgrc-mapping-design-phenomenology-fit-phenomenology-reader.md`
- `validation-lgrc-mapping-design-returnability-fit-ux-returnability-reviewer.md`
- `validation-lgrc-mapping-design-mechanism-risk-mechanism-design-critic.md`
- `validation-lgrc-mapping-design-organizational-value-business-organizational-value-reviewer.md`
- `interpretation-lgrc-mapping-design-validation-synthesis-qingxu.md`
- contradictory validation links:
- current acceptance state: positive with constraints; implementation may proceed only as a bounded read-only sidecar
