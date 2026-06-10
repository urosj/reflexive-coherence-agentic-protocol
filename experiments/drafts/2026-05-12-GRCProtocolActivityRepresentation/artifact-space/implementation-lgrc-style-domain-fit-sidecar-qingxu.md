# Implementation: Lgrc Style Domain Fit Sidecar

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Implemented root-side sidecar artifact
**Aspect:** Implementation
**Scope:** First concrete LGRC-style read-only sidecar for the `v0.3` domain-fit budget probe.
**Depends on:** `interpretation:interpretation-grc-activity-ux-final-closure-integration-qingxu`

## Purpose

This implementation creates the first concrete sidecar in the root experiment basin.

The sidecar maps the existing `experiments/2026-04-15-V03DomainFitBudgetProbe` basin into a source-backed LGRC-style causal replay. It does not mutate the source basin, does not run PyGRC, and does not replace `graph.json`, `show-budget`, markdown interpretations, basin budgets, or artifact weights.

The implementation is intentionally root-owned. The mapping-design and UX refinements supplied constraints and acceptance scenarios, but this first sidecar belongs in the root basin because it is the concrete thing that later refinements can turn into a reusable implementation proposal, spec, plan, and checklist.

## IMPLEMENTATION

- move:
  - implemented a compact source-backed replay sidecar over the `v0.3` domain-fit budget probe;
  - represented protocol activity as ordered events with source backlinks, authority labels, phenomenology rationales, budget/weight hints, topology notes, and misuse boundaries;
  - checked the result against the accepted UX scenario gate.
- reasoning:
  - the validated design allowed only a read-only sidecar before any runtime or CLI integration;
  - the UX refinement required concrete BDD-style behavior rather than an abstract claim that dynamic graphs are useful;
  - the source basin is a good target because it contains parent/child budget geometry, repaired protocol drift, retained inactive possibilities, and a separate `show-budget` usability validation.
- expected effect on coherence:
  - turns the earlier mixed-positive design state into a concrete artifact that can be validated;
  - preserves the distinction between structural authority, semantic authority, diagnostic budget/weight traces, and replay evidence;
  - makes the future implementation proposal narrower because the first implementation already exposes what the reusable object must contain.
- expected effect on returnability:
  - gives a returning agent a first-pass causal map of how the domain-fit basin reached its supported local result;
  - highlights which source files verify each event;
  - prevents `show-budget` from being overused for questions it does not answer, while explicitly conceding that `show-budget` remains better for current allocation questions.

## Sidecar Boundary

This artifact is:

- a read-only replay surface;
- a protocol-side implementation artifact;
- LGRC-style vocabulary applied to recorded protocol moves;
- source-backed by project-relative paths;
- diagnostic, not authoritative.

This artifact is not:

- a PyGRC runtime result;
- a claim that protocol artifacts are LGRC cells;
- a replacement for `graph.json`;
- a replacement for `show-budget`;
- a dashboard;
- an automatic router;
- a branch ranking;
- a merit, consensus, truth, reward, or productivity score.

## Source Packet

Target basin:

- `experiments/2026-04-15-V03DomainFitBudgetProbe`

Primary source surfaces:

- `experiments/2026-04-15-V03DomainFitBudgetProbe/README.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/basin-fingerprint.json`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/graph.json`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/index.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/proposal-v0-3-domain-fit-budget-test-qingxu-qingxu.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/implementation-root-budget-activation-qingxu.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/interpretation-root-comparison-validation-synthesis-qingxu.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/validation-root-show-budget-operator-usability-smith.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiAuthorCrossDisciplineTheory/README.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/README.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiStakeholderNegotiation/README.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/refinements/2026-04-15-ResearchOperationalReplay/README.md`

Design and acceptance sources:

- `../refinements/2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/interpretation-lgrc-mapping-design-validation-synthesis-qingxu.md`
- `../refinements/2026-05-12-GRCActivityRepresentationUXUtilityScenarios/artifact-space/interpretation-ux-utility-final-closure-synthesis-qingxu.md`
- `../refinements/2026-05-12-GRCActivityRepresentationUXUtilityScenarios/refinements/2026-05-12-AgentUseCaseScenarioProposals/artifact-space/implementation-concrete-bdd-sidecar-scenario-set-qingxu.md`

## Authority Legend

- structural authority:
  - source `graph.json`, basin relations, and CLI budget ledger;
- semantic authority:
  - source proposal, validation, interpretation, implementation, README, and fingerprint artifacts;
- budget/weight traces:
  - diagnostic hints from `show-budget` and graph ledger fields;
- replay authority:
  - this artifact only reconstructs and labels the recorded path;
- phenomenology authority:
  - labels are explanatory roles grounded in source artifacts, not new claims about runtime state.

## Implemented Sidecar Event Set

### Event E01: Root domain-fit probe opened

- event_id: `E01`
- event_order: `1`
- move_kind: `proposal_opened`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/proposal-v0-3-domain-fit-budget-test-qingxu-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/README.md`
- LGRC-style role: `originating_tension`
- phenomenology_rationale:
  - the proposal creates the unresolved question of whether `v0.3` improves domain comparison and whether the root can reveal differentiated attention across candidate domains.
- budget_hint:
  - root later receives initial basin budget `10.0`; this event itself is semantic origin, not budget proof.
- weight_hint:
  - source artifact currently remains weighted in the root surface, but weight is not proof of correctness.
- topology_annotation:
  - root basin establishes the parent comparison surface before child domains are explored.
- authority_note:
  - proposal and README authorize the question; they do not authorize a result.

### Event E02: Root budget activated

- event_id: `E02`
- event_order: `2`
- move_kind: `budget_activation`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/implementation-root-budget-activation-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/graph.json`
- LGRC-style role: `kinetic_enablement`
- phenomenology_rationale:
  - this is where the basin starts recording activity as budgeted structure rather than only prose; it converts the root from static proposal to active experiment.
- budget_hint:
  - `show-budget` reports initial budget `10.0`, current root `2.0`, and child basins `8.0`.
- weight_hint:
  - root activation is not the highest semantic conclusion, but it is structurally necessary for the later child allocation trace.
- topology_annotation:
  - no child path is selected yet; activation prepares the parent for distribution.
- authority_note:
  - `graph.json` and `show-budget` authorize conservation and allocation; this sidecar only repeats them as hints.

### Event E03: Theory child receives full comparative pass

- event_id: `E03`
- event_order: `3`
- move_kind: `child_refinement_opened_and_completed`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiAuthorCrossDisciplineTheory/README.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiAuthorCrossDisciplineTheory/basin-fingerprint.json`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiAuthorCrossDisciplineTheory/artifact-space/interpretation-theory-domain-first-comparison-validation-synthesis-qingxu.md`
- LGRC-style role: `supported_child_path`
- phenomenology_rationale:
  - the theory branch tests a high-fit multi-author, cross-discipline domain and reaches supported local closure after comparison against established theory-development methods.
- budget_hint:
  - `show-budget` reports child allocation `3.0`.
- weight_hint:
  - local child weights indicate the theory comparison pass and interpretation are active source surfaces, not cross-domain scores.
- topology_annotation:
  - graph-active child branch; not a root replacement.
- authority_note:
  - child artifacts authorize local support; root-level comparison still depends on the parent synthesis.

### Event E04: Research branch exposes repair value before support

- event_id: `E04`
- event_order: `4`
- move_kind: `child_refinement_with_protocol_repair`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/README.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/artifact-space/validation-activation-order-retrospective-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/artifact-space/validation-regime-intent-selection-retrospective-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/artifact-space/interpretation-research-domain-implementation-validation-synthesis-qingxu.md`
- LGRC-style role: `repair_path`
- phenomenology_rationale:
  - research collaboration becomes important because it does not merely support the domain-fit claim; it exposes activation-order and regime-selection gaps that v0.3 then repairs.
- budget_hint:
  - `show-budget` reports child allocation `3.0`.
- weight_hint:
  - repair retrospectives and implementation synthesis are meaningful even if not all local artifacts are high-weighted.
- topology_annotation:
  - graph-active path that is not simple reinforcement; it changes protocol understanding through repair.
- authority_note:
  - repair artifacts authorize the claim that this branch pressured the protocol; they do not make research the winner.

### Event E05: Operational replay child preserves null and inactive evidence

- event_id: `E05`
- event_order: `5`
- move_kind: `descendant_refinement_replay`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/refinements/2026-04-15-ResearchOperationalReplay/README.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/refinements/2026-04-15-ResearchOperationalReplay/artifact-space/artifact-null-result-retention-probe.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/refinements/2026-04-15-ResearchOperationalReplay/artifact-space/artifact-simulated-second-actor-reentry-packet.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/refinements/2026-04-15-ResearchOperationalReplay/artifact-space/interpretation-research-operational-replay-implementation-validation-synthesis-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/artifact-space/interpretation-research-operational-replay-descendant-resolution-qingxu.md`
- LGRC-style role: `retained_low_activity_evidence`
- phenomenology_rationale:
  - the child replay matters because it keeps null-result and second-actor re-entry evidence visible; this is exactly the kind of retained inactive or low-activity branch that a dynamic replay surface should not hide.
- budget_hint:
  - descendant budget is part of the research branch lineage rather than a root-level ranking signal.
- weight_hint:
  - low or localized weights do not erase the artifact; they affect local reading order only.
- topology_annotation:
  - descendant path nested under research, preserving a repair trail.
- authority_note:
  - source artifacts authorize the retained evidence; this sidecar must not inflate it into a cross-branch score.

### Event E06: Negotiation branch tests smoothness after repairs

- event_id: `E06`
- event_order: `6`
- move_kind: `child_refinement_smoothness_probe`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiStakeholderNegotiation/README.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiStakeholderNegotiation/artifact-space/proposal-v0-3-negotiation-domain-test-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiStakeholderNegotiation/artifact-space/interpretation-negotiation-domain-implementation-validation-synthesis-qingxu.md`
- LGRC-style role: `post_repair_smoothness_probe`
- phenomenology_rationale:
  - negotiation is important because it shows the refined v0.3 tooling can run more smoothly after the earlier repair line, even though it receives less root budget than the first two domains.
- budget_hint:
  - `show-budget` reports child allocation `2.0`.
- weight_hint:
  - lower child budget is descriptive of less structural attention, not lower merit.
- topology_annotation:
  - graph-active child branch; complementary rather than competitive in a winner-take-all sense.
- authority_note:
  - negotiation artifacts authorize local support and smoothness evidence; they do not create a final domain ranking.

### Event E07: Root synthesis closes the local comparison

- event_id: `E07`
- event_order: `7`
- move_kind: `root_interpretive_closure`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/interpretation-root-comparison-validation-synthesis-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/basin-fingerprint.json`
- LGRC-style role: `bounded_commitment`
- phenomenology_rationale:
  - the root synthesis transforms child evidence into a local verdict: the proposal passes locally, with three supported examples and bounded differentiation.
- budget_hint:
  - root distribution remains `3 / 3 / 2` across the three child domains, with root budget retained.
- weight_hint:
  - the interpretation has the strongest semantic weight in the root surface after normalization, matching its closure role.
- topology_annotation:
  - parent closure integrates child paths without collapsing them into one winner.
- authority_note:
  - this is the primary semantic authority for the local verdict; it explicitly does not prove universal domain fit or final ranking.

### Event E08: Smith validation confirms `show-budget` navigation value

- event_id: `E08`
- event_order: `8`
- move_kind: `operator_usability_validation`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/validation-root-show-budget-operator-usability-smith.md`
- LGRC-style role: `externalized_operator_observation`
- phenomenology_rationale:
  - this event records how another operator's navigation changed when using `show-budget`: from file-hopping to directed investigation.
- budget_hint:
  - `show-budget` exposes initial budget, root/child split, conservation, and child allocations directly.
- weight_hint:
  - Smith's validation is weighted as an important usability surface, but it remains evidence about operator behavior, not authority over the whole basin.
- topology_annotation:
  - graph-active validation path that is not reinforcement of a domain; it validates the tool surface.
- authority_note:
  - Smith validates `show-budget` utility; this sidecar must concede that `show-budget` wins for current allocation.

### Event E09: Near-closure risk rejected as unhealthy interpretation

- event_id: `E09`
- event_order: `9`
- move_kind: `premature_closure_risk`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/interpretation-root-comparison-validation-synthesis-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/validation-root-comparison-currency-mechanism-design-critic.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/README.md`
- LGRC-style role: `blocked_scoreboard_closure`
- phenomenology_rationale:
  - the root has enough evidence to stop the phase, but a different closure would be unhealthy: reading `3 / 3 / 2`, event count, or branch activity as a ranked verdict about best domains.
- budget_hint:
  - budget distribution is descriptive activity geometry only.
- weight_hint:
  - weights are local reading-order and emphasis signals, not cross-branch truth or merit.
- topology_annotation:
  - closure boundary around the comparison phase; retained possibility of a future fourth domain only if a specific unresolved contrast appears.
- authority_note:
  - source interpretation blocks scoreboard drift; this sidecar must surface the blocked misuse, not reproduce it.

### Event E10: Fourth-domain branch retained inactive

- event_id: `E10`
- event_order: `10`
- move_kind: `inactive_branch_retained`
- source_backlinks:
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/interpretation-root-comparison-validation-synthesis-qingxu.md`
  - `experiments/2026-04-15-V03DomainFitBudgetProbe/README.md`
- LGRC-style role: `dormant_contrast`
- phenomenology_rationale:
  - the root explicitly stops rather than widening by inertia; a fourth domain remains possible only as a specific future pressure, so it should be visible as inactive retained potential.
- budget_hint:
  - no current root budget is allocated to a fourth domain.
- weight_hint:
  - no artifact weight exists for the branch because no branch artifact exists yet.
- topology_annotation:
  - absent child path retained as semantic boundary, not as graph node.
- authority_note:
  - this event is inferred from explicit source text; it is not a structural node in the source graph.

## Sidecar Comparison Against Existing Surfaces

### Compared with `graph.json`

`graph.json` is better for structural authority: node existence, dependency edges, refinements, ledger fields, and validation compatibility.

The sidecar adds causal replay order and role labeling. It helps answer why a path mattered, but it must defer to `graph.json` if structure disagrees.

### Compared with `show-budget`

`show-budget` is better for current budget allocation, conservation, child distribution, and artifact weight surfaces.

The sidecar adds how those surfaces became semantically meaningful: activation, branch exploration, repair, smoothness test, synthesis, and blocked scoreboard interpretation.

### Compared with artifact weights

Artifact weights are better for local reading emphasis inside the basin.

The sidecar adds why a lower-weight or inactive path may still matter, especially repair traces, null-result retention, and blocked closure risks.

### Compared with interpretation artifacts

Interpretations are better for authoritative semantic conclusions.

The sidecar adds handoff compression by placing those conclusions into an ordered replay and linking each event to its source.

## BDD Acceptance Check

### Common meta-gate

Result: pass locally.

- every event has project-relative source backlinks;
- every event has an `authority_note`;
- every event has a `phenomenology_rationale`;
- budget and weight values are diagnostic hints only;
- the artifact distinguishes structure, semantics, budget/weight traces, and replay evidence;
- retained inactive or low-activity evidence is visible through `E05` and `E10`.

### Scenario 1: Long-gap re-entry

Result: pass locally.

The event sequence `E01` through `E10` gives a returning actor a bounded reconstruction path before reading all source files. Verification still goes through source artifacts.

### Scenario 2: Implementation drift recovery

Result: pass locally.

The sidecar makes stale implementation drift visible by showing the accepted closure boundary: no fourth domain by inertia, no scoreboard interpretation, and no runtime/PyGRC integration.

### Scenario 3: Handoff coordination cost

Result: pass locally.

Minimum verification set:

- `experiments/2026-04-15-V03DomainFitBudgetProbe/README.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/interpretation-root-comparison-validation-synthesis-qingxu.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/artifact-space/validation-root-show-budget-operator-usability-smith.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiAuthorCrossDisciplineTheory/README.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-ScientificResearchCollaboration/README.md`
- `experiments/2026-04-15-V03DomainFitBudgetProbe/refinements/2026-04-15-MultiStakeholderNegotiation/README.md`

### Scenario 4: Anti-ranking drift control

Result: pass locally.

Safety labels implemented by this sidecar:

- `activity_not_merit`
- `budget_not_rank`
- `weight_not_truth`
- `inactive_but_semantically_required`
- `show_budget_better_for_current_allocation`
- `not_runtime_claim`

### Scenario 5: LGRC boundary audit control

Result: pass locally.

Every event is explicitly described as protocol replay evidence, not PyGRC runtime state. LGRC terms remain analogical and diagnostic.

### Scenario 6: Show-budget wins control

Result: pass locally.

For the question "where is current budget allocated?", the correct surface is still:

`python3 implementation/src/rc_basins_cli.py show-budget experiments/2026-04-15-V03DomainFitBudgetProbe`

The sidecar should not answer that better than `show-budget`.

## Implementation Verdict

The sidecar earns a bounded local implementation result.

It adds useful structure where the question is:

- how did this state become current?
- which repair paths changed the protocol?
- which low-activity or inactive branches still matter?
- which closure readings are explicitly blocked?
- what should a returning agent read first to verify the current state?

It does not add value where the question is:

- what is the current budget distribution?
- which artifacts are currently weighted highest?
- what does the authoritative graph contain?
- what is the semantic verdict?

Those remain better answered by `show-budget`, `graph.json`, and interpretation artifacts.

The next useful refinement is to turn this implementation into a reusable implementation proposal:

- one spec plus plan;
- one operational checklist;
- explicit pass/fail tests for when the sidecar should not be built.

## Validation state

- positive validation links:
  - `interpretation-grc-activity-ux-final-closure-integration-qingxu.md`
  - `refinements/2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/interpretation-lgrc-mapping-design-validation-synthesis-qingxu.md`
  - `refinements/2026-05-12-GRCActivityRepresentationUXUtilityScenarios/refinements/2026-05-12-AgentUseCaseScenarioProposals/artifact-space/implementation-concrete-bdd-sidecar-scenario-set-qingxu.md`
- contradictory validation links:
  - none at implementation time
- current acceptance state: implemented-root-sidecar-ready-for-refinement-into-spec-plan-checklist
