# Artifact: Sidecar Grc Activity Representation Evaluation

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Sidecar filled for prototype evaluation
**Aspect:** Artifact
**Scope:** Read-only LGRC-style protocol activity sidecar for `../../..`.
**Depends on:** `interpretation:interpretation-tooling-proposal-validation-synthesis-qingxu`

## User Question

Does the sidecar tooling prototype improve returnability for the GRCProtocolActivityRepresentation basin compared with README, show-budget, graph, and interpretation surfaces?

## Purpose

This sidecar evaluates the basin-local sidecar tooling prototype by using it on the GRC protocol activity representation experiment itself. The question is whether a scaffolded LGRC-style replay makes the root basin easier to re-enter and evaluate than reading `README.md`, `show-budget`, `graph.json`, artifact weights, and interpretation artifacts separately.

The expected value is not a new authority surface. The expected value is a compact replay of how the basin moved from root question to mapping/UX refinements, then to root sidecar implementation, reusable spec/checklist, basin-local tooling prototype, and budget-skeleton redistribution.

## Sidecar Boundary

This sidecar is:

- read-only relative to the source basin;
- source-backed replay evidence;
- subordinate to `graph.json`, `show-budget`, artifact weights, and interpretation artifacts;
- LGRC-style vocabulary applied to recorded protocol moves.

This sidecar is not:

- not PyGRC runtime output;
- semantic generation;
- automatic LGRC role assignment;
- phenomenology inference from graph shape;
- visualization, routing, ranking, dashboarding, or replacement authority.

## Source Packet

- target basin path: `../../..`
- source `README.md`: `../../../README.md`
- source `basin-fingerprint.json`: `../../../basin-fingerprint.json`
- source `artifact-space/graph.json`: `../../../artifact-space/graph.json`
- source `artifact-space/index.md`: `../../../artifact-space/index.md`
- decisive proposal artifacts:
  - `../../../artifact-space/proposal-grc-protocol-activity-representation-test-qingxu.md`
  - `../../../artifact-space/proposal-grc-protocol-activity-representation-child-refinement-integration-qingxu.md`
  - `proposal-sidecar-scaffold-and-lint-tooling-qingxu.md`
- decisive validation artifacts:
  - `../../2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/interpretation-lgrc-mapping-design-validation-synthesis-qingxu.md`
  - `../../2026-05-12-GRCActivityRepresentationUXUtilityScenarios/artifact-space/interpretation-ux-utility-final-closure-synthesis-qingxu.md`
  - `interpretation-tooling-proposal-validation-synthesis-qingxu.md`
- decisive interpretation artifacts:
  - `../../../artifact-space/interpretation-grc-activity-ux-final-closure-integration-qingxu.md`
  - `../../../artifact-space/interpretation-sidecar-spec-checklist-parent-integration-qingxu.md`
- relevant implementation artifacts:
  - `../../../artifact-space/implementation-lgrc-style-domain-fit-sidecar-qingxu.md`
  - `implementation-sidecar-tooling-prototype-copy-qingxu.md`
- relevant child or descendant basin READMEs:
  - `../../2026-05-12-LGRCProtocolActivityMappingDesign/README.md`
  - `../../2026-05-12-GRCActivityRepresentationUXUtilityScenarios/README.md`
  - `../../2026-05-12-SidecarImplementationSpecAndChecklist/README.md`
  - `../README.md`
- command surfaces used:
  - `python3 implementation/src/rc_basins_cli.py show-budget ../../..`

## Authority Legend

- structural authority:
  - `graph.json`, basin relations, CLI ledger state, and validation-compatible graph structure.
- semantic authority:
  - proposal, validation, interpretation, implementation, README, and fingerprint text.
- budget/weight traces:
  - diagnostic hints only; not rank, merit, truth, consensus, reward, or priority.
- replay evidence:
  - this sidecar's reconstruction only; not authority.
- phenomenology labels:
  - explanatory roles grounded in source artifacts, not runtime claims.

## Event Replay Set

### Event E01: Root experiment opened

- event_id: `E01`
- event_order: `1`
- move_kind: `root_proposal_opened`
- source_backlinks:
  - `../../../artifact-space/proposal-grc-protocol-activity-representation-test-qingxu.md`
  - `../../../README.md`
- LGRC-style role: `originating_tension`
- phenomenology_rationale:
  - the root proposal opens the question of whether GRC/LGRC-style activity representation can improve understanding, coordination, interpretation, navigation, and returnability beyond the current protocol graph plus v0.3 budget/weight surfaces.
- budget_hint:
  - root basin later receives and conserves `5.0` total budget.
- weight_hint:
  - root proposal remains weighted as a load-bearing origin, but not as proof of the final result.
- topology_annotation:
  - root basin anchors all later refinements.
- authority_note:
  - the proposal authorizes the question only; it does not prove the sidecar or tooling value.

### Event E02: Mapping-design refinement validates sidecar boundary

- event_id: `E02`
- event_order: `2`
- move_kind: `child_refinement_validation`
- source_backlinks:
  - `../../2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/interpretation-lgrc-mapping-design-validation-synthesis-qingxu.md`
  - `../../2026-05-12-LGRCProtocolActivityMappingDesign/README.md`
- LGRC-style role: `boundary_forming_path`
- phenomenology_rationale:
  - the mapping child converts the root's mixed-positive question into a bounded implementation direction: read-only, source-backed, LGRC-style replay rather than PyGRC runtime integration or dashboard replacement.
- budget_hint:
  - root skeleton currently assigns this child `1.0`, marking it as a foundation rather than the current frontier.
- weight_hint:
  - its interpretation and proposal remain high local surfaces because they define the implementation boundary.
- topology_annotation:
  - first load-bearing child branch under the root.
- authority_note:
  - this child authorizes the sidecar boundary; it does not authorize live protocol-tool changes.

### Event E03: UX refinement makes utility falsifiable

- event_id: `E03`
- event_order: `3`
- move_kind: `child_refinement_ux_gate`
- source_backlinks:
  - `../../2026-05-12-GRCActivityRepresentationUXUtilityScenarios/artifact-space/interpretation-ux-utility-final-closure-synthesis-qingxu.md`
  - `../../2026-05-12-GRCActivityRepresentationUXUtilityScenarios/refinements/2026-05-12-AgentUseCaseScenarioProposals/artifact-space/implementation-concrete-bdd-sidecar-scenario-set-qingxu.md`
- LGRC-style role: `acceptance_gate`
- phenomenology_rationale:
  - the UX branch prevents "dynamic representation is useful" from staying abstract by defining concrete BDD-style scenarios: long-gap re-entry, drift recovery, handoff cost, anti-ranking, LGRC boundary audit, and show-budget wins control.
- budget_hint:
  - root skeleton currently assigns this child `0.75`, preserving it as a gate while giving more attention to reusable spec/tooling.
- weight_hint:
  - final UX closure and scenario integration remain active local reading surfaces.
- topology_annotation:
  - child plus nested child supplies the evaluation gate for sidecar implementation.
- authority_note:
  - UX artifacts authorize acceptance criteria, not runtime claims.

### Event E04: Root sidecar implementation lands

- event_id: `E04`
- event_order: `4`
- move_kind: `root_implementation`
- source_backlinks:
  - `../../../artifact-space/implementation-lgrc-style-domain-fit-sidecar-qingxu.md`
  - `../../../artifact-space/interpretation-grc-activity-ux-final-closure-integration-qingxu.md`
- LGRC-style role: `first_concrete_replay_surface`
- phenomenology_rationale:
  - the root sidecar implementation turns the design and UX constraints into a concrete replay over `experiments/2026-04-15-V03DomainFitBudgetProbe`, proving the sidecar can exist as a markdown artifact before tooling.
- budget_hint:
  - root artifact weights place this implementation near the top of the local surface.
- weight_hint:
  - root implementation weight is `1.3`, immediately below the later parent integration interpretation.
- topology_annotation:
  - root-owned implementation, not child-owned, so it can become the source for reusable guidance.
- authority_note:
  - the implementation proves only a local artifact instance; it does not prove generalized tooling.

### Event E05: Spec/checklist refinement generalizes the instance

- event_id: `E05`
- event_order: `5`
- move_kind: `child_refinement_specification`
- source_backlinks:
  - `../../2026-05-12-SidecarImplementationSpecAndChecklist/artifact-space/interpretation-sidecar-spec-validation-synthesis-qingxu.md`
  - `../../2026-05-12-SidecarImplementationSpecAndChecklist/artifact-space/artifact-sidecar-implementation-checklist.md`
  - `../../../artifact-space/interpretation-sidecar-spec-checklist-parent-integration-qingxu.md`
- LGRC-style role: `reusable_skeleton_extraction`
- phenomenology_rationale:
  - this refinement extracts a repeatable sidecar skeleton from the concrete root implementation and validates two tightenings: declare the user question and avoid default sorting by activity-like quantities.
- budget_hint:
  - root skeleton currently assigns this child `1.25`, the largest child allocation, because it defines the reusable load-bearing form.
- weight_hint:
  - root parent integration interpretation is highest weighted at `1.35`.
- topology_annotation:
  - child result is reintegrated into the root as the accepted route toward tooling.
- authority_note:
  - this branch authorizes scaffold/lint proposal work only; it explicitly rejects semantic generation and visualization.

### Event E06: Tooling prototype basin opens and validates bounded tooling

- event_id: `E06`
- event_order: `6`
- move_kind: `child_refinement_tooling_proposal`
- source_backlinks:
  - `proposal-sidecar-scaffold-and-lint-tooling-qingxu.md`
  - `interpretation-tooling-proposal-validation-synthesis-qingxu.md`
- LGRC-style role: `operationalization_path`
- phenomenology_rationale:
  - this branch asks whether the reusable sidecar skeleton can be supported by tooling without modifying live protocol tools or over-automating semantics.
- budget_hint:
  - root skeleton currently assigns this child `1.0`, showing it as a live operational path but not the whole skeleton.
- weight_hint:
  - child interpretation weight is `1.1`; proposal weight is `1.0`; prototype implementation weight is `0.8`.
- topology_annotation:
  - current child branch under root, with basin-local prototype files.
- authority_note:
  - the tooling proposal authorizes basin-local prototype copies in this experiment, not changes to `implementation/src`.

### Event E07: Prototype copies are implemented inside the basin

- event_id: `E07`
- event_order: `7`
- move_kind: `basin_local_prototype_implementation`
- source_backlinks:
  - `implementation-sidecar-tooling-prototype-copy-qingxu.md`
  - `../prototype-tools/rc_basins_cli_sidecar_prototype.py`
  - `../prototype-tools/protocol_lint_sidecar_prototype.py`
  - `../prototype-tools/test_sidecar_prototype.py`
- LGRC-style role: `safe_experimental_instantiation`
- phenomenology_rationale:
  - the prototype implements the accepted scaffold/lint behavior in copied scripts inside the basin, preserving experimental evidence without changing live protocol scripts.
- budget_hint:
  - tooling child has current root budget `1.0` in the root skeleton.
- weight_hint:
  - prototype implementation is weighted `0.8`, below its validating interpretation because it is useful but not yet protocol implementation.
- topology_annotation:
  - basin-local implementation under tooling child; no live implementation tree mutation.
- authority_note:
  - prototype files prove local feasibility only; they are not available as production commands.

### Event E08: Budget redistributed into skeleton form

- event_id: `E08`
- event_order: `8`
- move_kind: `budget_skeleton_redistribution`
- source_backlinks:
  - `../../../README.md`
  - `../../../iteration-15.md`
  - `../../../artifact-space/graph.json`
- LGRC-style role: `coarse_grained_structure_field`
- phenomenology_rationale:
  - the budget surface is explicitly reinterpreted as skeleton load-bearing structure rather than leftover task fuel, giving the next returning actor a coarse map of what currently holds the basin together.
- budget_hint:
  - root `1.0`; mapping `1.0`; UX `0.75`; spec/checklist `1.25`; tooling `1.0`; total `5.0` conserved.
- weight_hint:
  - root artifact weights still guide local artifact reading, while basin budgets guide coarse structure.
- topology_annotation:
  - parent-level redistribution over root and four child basins.
- authority_note:
  - budget skeleton is navigation guidance, not rank, reward, merit, or completion.

### Event E09: This evaluation sidecar bootstraps the prototype on the live experiment

- event_id: `E09`
- event_order: `9`
- move_kind: `prototype_self_application`
- source_backlinks:
  - `artifact-sidecar-grc-activity-representation-evaluation.md`
  - `../prototype-tools/rc_basins_cli_sidecar_prototype.py`
  - `../prototype-tools/protocol_lint_sidecar_prototype.py`
- LGRC-style role: `self_hosted_returnability_probe`
- phenomenology_rationale:
  - using the prototype to scaffold this sidecar tests whether the tool reduces blank-page and shape-drift friction on a real basin, not only in a smoke test.
- budget_hint:
  - no new parent budget change; this is local artifact activity inside the tooling child.
- weight_hint:
  - this artifact should be weighted after lint/evaluation, not treated as accepted just because it exists.
- topology_annotation:
  - sidecar artifact in tooling child targets the root source basin.
- authority_note:
  - this event is evidence about prototype use, not a final verdict about adopting the prototype into live tools.

## Comparison Against Existing Surfaces

### Compared with `graph.json`

`graph.json` is better for node/edge authority, current child basin registration, and ledger fields. This sidecar adds causal order and role interpretation: why mapping, UX, root implementation, spec/checklist, tooling prototype, and budget redistribution mattered as a sequence.

### Compared with `show-budget`

`show-budget` is better for the current allocation: root `1.0`, mapping `1.0`, UX `0.75`, spec/checklist `1.25`, tooling `1.0`, conserved at `5.0`. This sidecar adds why that allocation now reads as skeleton rather than leftover fuel.

### Compared with Artifact Weights

Artifact weights are better for local reading order inside a basin. The sidecar adds cross-surface replay, while preserving that artifact weight is not truth, rank, merit, consensus, or reward.

### Compared with Interpretation Artifacts

Interpretation artifacts are better for authoritative semantic conclusions. This sidecar compresses the handoff route by pointing to the decisive interpretations and explaining how they connect.

## BDD Acceptance Check

### Common Meta-Gate

Result: `pass locally`

The scaffold gave the required sections and event field shape. Manual filling was still required for event significance, LGRC-style role, and phenomenology rationale, which is the intended boundary.

### Long-Gap Re-Entry

Result: `pass locally`

A returning actor can read the nine-event replay and see the path from root question to prototype self-application before opening all child basins.

### Implementation Drift Recovery

Result: `pass locally`

The replay makes clear that live protocol tools remain unchanged and the implementation exists only as basin-local prototype copies.

### Handoff Coordination Cost

Result: `pass locally`

The sidecar gives a minimum verification route: root README, parent integration interpretation, spec/checklist synthesis, tooling synthesis, prototype implementation artifact, and prototype smoke test.

### Anti-Ranking Drift Control

Result: `pass locally`

The replay labels budgets and weights as diagnostic structural attention only. Its event order is causal/source order, not a non-ranking diagnostic sort by budget, weight, event count, activity, or recency.

### LGRC Boundary Audit

Result: `pass locally`

The sidecar uses LGRC-style roles as manually authored replay labels and states that this is not PyGRC runtime output.

### Show-Budget Wins Control

Result: `pass locally`

For current budget allocation, `show-budget` is still the correct tool. This sidecar only explains the causal path and semantic meaning of the skeleton redistribution.

## Validation State

- positive validation links:
- contradictory validation links:
- current acceptance state: sidecar-filled-ready-for-prototype-lint-and-interpretation
