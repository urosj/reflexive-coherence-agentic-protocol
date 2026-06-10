# Proposal: Lgrc Boundary Audit

**Agent:** GRC LGRC Reader
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Agent-owned use case for auditing the boundary between LGRC-style replay and PyGRC runtime claims.
**Depends on:** `proposal-agent-use-case-scenario-exercise-qingxu.md`

## Purpose

Define a GRC/LGRC Reader use case for checking whether the proposed read-only activity sidecar stays within LGRC-style causal-history evidence. The goal is to prevent the sidecar from being mistaken for a live PyGRC runtime, graph authority, or semantic proof engine.

## PROPOSAL

### Agent problem

As the GRC/LGRC Reader, my boundary problem is that LGRC vocabulary can make a replay artifact look more powerful than it is. If the sidecar uses words like causal history, packet, topology, route, or coherence without strict source backlinks and authority labels, later agents may read it as a PyGRC runtime result rather than a protocol-side reconstruction of recorded basin activity.

### Actor

The actor is a later technical reviewer who understands GRC/LGRC enough to check boundary claims, but who did not participate in the original basin work.

### Current v0.3 baseline

The current v0.3 surfaces already provide:

- `graph.json` as structural authority.
- `show-budget` as budget and child-allocation legibility.
- artifact weights as local ordering hints.
- interpretation artifacts as semantic closure and decision memory.
- validation artifacts as pressure records.

These surfaces show accepted state and allocation, but they do not compactly answer how an apparent causal path was reconstructed from proposal, validation, repair, interpretation, budget transfer, and refinement events. A later reader must manually follow files to distinguish "LGRC-style replay evidence" from "runtime claim."

### Desired sidecar behavior

The sidecar should provide a read-only causal-history audit trail with explicit boundary labels. Each event should state:

- which protocol artifact or graph relation it was reconstructed from;
- which protocol move it represents;
- whether the event is replay evidence, semantic interpretation, or structural authority;
- whether any LGRC term is being used as an analogy, a diagnostic label, or a directly imported PyGRC concept;
- why the event does not imply runtime execution, live topology mutation, automatic routing, ranking, or activity-as-merit.

The sidecar should make boundary checking easier, not replace the protocol surfaces.

### BDD sketch

**Given** a later reviewer opens the sidecar after the basin has produced proposal, validation, refinement, and interpretation artifacts.

**When** the reviewer sees an event labeled as a causal-history route from parent mixed signal to child refinement resolution.

**Then** the sidecar must show the exact source artifacts, event kind, local order, authority level, and LGRC-boundary note explaining that this is reconstructed replay evidence, not a PyGRC runtime trace.

**And** the reviewer must be able to jump back to the authoritative artifact or `graph.json` relation for each event.

**And** at least one event must show a graph-active path that is not reinforcement, plus one closure-like event that is not treated as healthy semantic closure.

**But** if the sidecar presents route mass, activity density, or topology language as ranking, truth, merit, or automatic next-action authority, the scenario fails.

### Observable output

The sidecar should produce a compact boundary-audit view such as:

- `event_id`
- `event_order`
- `source_artifact`
- `source_graph_relation`
- `protocol_move_kind`
- `lgrc_replay_label`
- `authority_label`
- `phenomenology_role`
- `boundary_note`
- `not_runtime_claim`
- `not_ranking_signal`
- `rejected_misuse`

The useful output is not a visualization by itself. The useful output is a trace that lets a reviewer say: "This replay is source-backed and bounded; this is not claiming that PyGRC ran the basin."

### Required source backlinks

Every event must backlink to at least one of:

- a proposal artifact;
- a validation artifact;
- an interpretation artifact;
- a retrospective or repair artifact;
- a `graph.json` node or edge;
- a budget transfer or artifact-weight update visible through v0.3 tooling.

Events without backlinks should either be rejected or marked as speculative notes outside the causal-history sidecar.

### Pass condition

This use case passes if a later GRC/LGRC Reader can verify, with less file-hopping than the current v0.3 baseline, that the sidecar is only replaying source-backed protocol activity and is not making runtime, ranking, semantic-authority, or automatic-routing claims.

### Fail condition

This use case fails if the sidecar:

- requires more reading than the existing v0.3 surfaces to check the boundary;
- cannot backlink events to source artifacts or graph relations;
- uses LGRC/PyGRC terms without authority labels;
- treats activity as merit or truth;
- hides inactive, null, or low-activity branches;
- implies direct PyGRC runtime integration happened.

### Rejected misuse

This proposal rejects using the sidecar as:

- a ranking dashboard;
- a replacement for `graph.json`;
- a replacement for interpretation artifacts;
- an automatic routing or recommendation engine;
- a proof that a basin is coherent because it is graph-active;
- evidence that PyGRC runtime execution occurred;
- a way to convert budget, weight, or activity into merit.

### Proposed continuation

Write one concrete scenario artifact that tests this boundary-audit use case against `experiments/2026-04-15-V03DomainFitBudgetProbe`. The scenario should include at least one normal replay event, one graph-active non-reinforcement event, one closure-like but unhealthy or incomplete event, and one explicit case where existing `show-budget` remains the better surface.

### Why this over alternatives

This use case should come before implementation because it checks the main GRC/LGRC risk directly: overclaim. A sidecar that cannot keep replay evidence separate from runtime authority should not be implemented, even if it is visually or narratively useful.

### Expected effect on coherence

The scenario should strengthen coherence by preserving a clean separation between protocol authority, semantic interpretation, and LGRC-style replay evidence.

### Expected effect on returnability

The scenario should improve returnability for technical reviewers by making it easier to audit why a dynamic trace exists and what it is not allowed to prove.

### Likely validation questions

- Can a later reviewer verify every event from source-backed protocol evidence?
- Does the sidecar reduce boundary-checking effort without turning activity into authority?
- Are PyGRC runtime integration and automatic routing still clearly out of scope?

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: proposed for cross-validation
