# Implementation: Concrete Bdd Sidecar Scenario Set

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Implemented scenario artifact
**Aspect:** Implementation
**Scope:** Concrete BDD scenario set for deciding whether the LGRC-style sidecar implementation earns its UX utility claim.
**Depends on:** `interpretation-cross-validation-consensus-synthesis-qingxu.md`

## Purpose

This implementation turns the cross-validated agent use cases into a compact concrete BDD scenario artifact. It is the implementation of this nested use-case basin: not the sidecar itself, but the scenario gate the sidecar must later satisfy.

## IMPLEMENTATION

- move:
  - created a concrete scenario set with three primary utility scenarios, two safety/control scenarios, one BDD meta-gate, and one explicit `show-budget` wins control.
- reasoning:
  - cross-validation accepted all six agent-owned use cases with constraints;
  - the parent UX gate required concrete scenarios before sidecar implementation;
  - implementation should now be judged against observable sidecar behavior rather than abstract representational promise.
- expected effect on coherence:
  - preserves the distinction between current v0.3 authority surfaces and the proposed read-only sidecar;
  - prevents the sidecar from becoming a ranking layer, dashboard, automatic router, authority replacement, or PyGRC runtime claim;
  - makes adoption falsifiable through pass/fail behavior.
- expected effect on returnability:
  - gives future implementers a concrete test suite for long-gap re-entry, implementation drift recovery, handoff compression, and safety controls.

## Common BDD Meta-Gate

Every sidecar scenario must satisfy this gate.

### Required Fields

Each scenario must include:

- `Scenario`;
- `Actor`;
- `Given`;
- `When`;
- `Then`;
- `Observable sidecar output`;
- `Existing v0.3 baseline`;
- `New sidecar utility`;
- `Required source backlinks`;
- `Pass condition`;
- `Fail condition`;
- `Rejected misuse`.

### Common Pass Requirements

The sidecar output passes only if:

- every event has a project-relative source backlink;
- every event has an `authority_note`;
- every phenomenological role has a source-backed rationale;
- budget and weight values are labeled as diagnostic hints only;
- the output distinguishes structural authority, semantic interpretation, budget/weight traces, and replay evidence;
- the actor can answer the scenario question with fewer arbitrary reads or clearer verification than the v0.3 baseline;
- at least one retained inactive, null, disabled, rejected, or low-activity branch remains visible where semantically relevant.

### Common Fail Requirements

The sidecar output fails if:

- it ranks agents, artifacts, basins, validators, branches, or continuations;
- it presents activity, event count, budget, weight, graph density, recency, or route language as merit, truth, consensus, or priority;
- it becomes a dashboard, automatic router, or replacement for `graph.json`, `show-budget`, artifact weights, or interpretation artifacts;
- it implies direct PyGRC runtime execution;
- it hides source artifacts behind unsourced replay statements;
- it requires more reading than the existing v0.3 stack for the same task.

## Scenario 1: Long-Gap Re-Entry

### Actor

Returning agent or reviewer entering the basin after a long context gap.

### Given

The source basin contains an initial proposal, mixed validation pressure, a child refinement, integration validation, interpretation artifacts, and v0.3 budget/weight surfaces.

### When

The actor asks: "How did this basin reach its current accepted or blocked state?"

### Then

The sidecar returns an ordered source-backed replay from originating proposal through validation pressure, refinement opening, refinement result, integration validation, and current interpretation.

### Observable sidecar output

A compact ordered trace with rows for:

- originating proposal event;
- mixed validation pressure event;
- refinement-opened event;
- refinement-result event;
- parent integration validation event;
- current interpretation event;
- unresolved or retained low-activity pressure, if still relevant.

### Existing v0.3 baseline

The actor can read `README.md`, `basin-fingerprint.json`, `show-budget`, `graph.json`, artifact weights, validations, and interpretations. This is authoritative but can require arbitrary file-hopping to reconstruct event order.

### New sidecar utility

The sidecar should reduce arbitrary first-pass reading by showing the causal path before the actor verifies authoritative source artifacts.

### Required source backlinks

Every trace row must link to a proposal, validation, interpretation, refinement README, graph relation, budget transfer, or weight update.

### Pass condition

The actor can identify why implementation is allowed, paused, or constrained and which files verify that answer before reading the whole basin linearly.

### Fail condition

The sidecar duplicates `show-budget` or README prose without explaining causal sequence, or it requires the actor to inspect all original files before the trace is useful.

### Rejected misuse

Using replay order as priority, merit, or automatic reading command.

## Scenario 2: Implementation Drift Recovery

### Actor

Protocol-maintenance agent about to implement the next move.

### Given

An older proposal appears implementation-relevant, but later validations and refinements narrowed the accepted continuation.

### When

The actor asks: "What is the currently accepted implementation boundary, and which earlier implementation paths are now too broad?"

### Then

The sidecar identifies the latest authoritative interpretation, the child refinement that resolved the mixed signal, and explicit blocked or deferred expansions.

### Observable sidecar output

A replay block with:

- accepted next move;
- source interpretation;
- required constraints;
- rejected or deferred expansions;
- advisory `next_read` source links, clearly labeled as non-routing hints.

### Existing v0.3 baseline

The actor can recover this by reading the latest interpretation and validation chain. The risk is starting from a stale proposal because it is more visible or familiar.

### New sidecar utility

The sidecar should make stale implementation intent visible by showing how the accepted boundary changed across validation and interpretation.

### Required source backlinks

Backlink to the stale proposal, narrowing validations, resolving child interpretation, and final parent or child interpretation.

### Pass condition

The actor can correctly state:

- what may be implemented;
- what may not be implemented;
- which constraints must be preserved;
- which artifacts authorize the answer.

### Fail condition

The sidecar turns `next_read` into an automatic route, makes the stale proposal look accepted, or presents the sidecar itself as authority.

### Rejected misuse

Automatic work routing, replacing interpretation artifacts, or treating activity volume as implementation authorization.

## Scenario 3: Handoff Coordination Cost

### Actor

Second actor receiving the basin from a coordinator or prior agent.

### Given

The basin has enough proposal, validation, refinement, and interpretation history that a full handoff requires many file reads.

### When

The second actor asks: "What minimum source-backed path should I inspect to resume responsibly?"

### Then

The sidecar provides a compact handoff trace and a minimum verification reading set.

### Observable sidecar output

A handoff table with:

- decisive move;
- why it mattered;
- source artifact;
- required verification link;
- inactive or rejected path note, if relevant;
- authority note.

### Existing v0.3 baseline

The actor can read all major artifacts and reconstruct the path manually. This is rigorous but costly.

### New sidecar utility

The sidecar should reduce coordination cost by identifying the smallest source-backed artifact set needed to verify current state and next bounded action.

### Required source backlinks

Every handoff claim must link to proposal, validation, interpretation, refinement, graph relation, or budget/weight evidence.

### Pass condition

The second actor can correctly summarize the current accepted state, decisive path, implementation constraints, and verification artifacts with materially less arbitrary file-hopping.

### Fail condition

The sidecar becomes a productivity metric, dashboard, or substitute for reading authoritative verification artifacts.

### Rejected misuse

Measuring handoff value by throughput, event count, agent activity, or branch activity.

## Scenario 4: Anti-Ranking Drift Control

### Actor

Mechanism-risk reviewer checking sidecar misuse.

### Given

One branch or artifact has more events, budget movement, links, or recent activity than another branch that remains semantically important.

### When

The actor asks: "Is sidecar activity being misread as merit, authority, or routing advice?"

### Then

The sidecar exposes diagnostic-only labels and preserves low-activity, null, inactive, or retained branches when they matter.

### Observable sidecar output

A safety section with categorical warnings such as:

- `activity_not_merit`;
- `high_activity_without_acceptance`;
- `inactive_but_semantically_required`;
- `dashboard_drift_risk`;
- `show_budget_better_for_current_allocation`.

### Existing v0.3 baseline

`show-budget`, graph structure, artifact weights, and interpretations expose authority and allocation, but they do not necessarily reveal where activity prominence might be overread.

### New sidecar utility

The sidecar should make misuse easier to catch without creating a competing score.

### Required source backlinks

Every warning must link to a validation, interpretation, budget/weight trace, graph relation, or proposal source.

### Pass condition

The actor can identify at least one possible activity-as-merit misreading and the source-backed reason it is invalid.

### Fail condition

The sidecar sorts, ranks, scores, colors, or otherwise foregrounds activity in a way that implies priority, quality, or correctness.

### Rejected misuse

Ranking, leaderboards, productivity metrics, automatic routing, or treating budget/weight/activity as merit.

## Scenario 5: LGRC Boundary Audit Control

### Actor

GRC/LGRC technical reviewer.

### Given

The sidecar uses LGRC-style terms such as causal history, event order, route, topology, replay, or boundary.

### When

The reviewer asks: "Is this trace clearly bounded as protocol-side replay evidence rather than PyGRC runtime execution?"

### Then

The sidecar labels each event as reconstructed protocol replay and explicitly distinguishes it from PyGRC runtime state.

### Observable sidecar output

An audit view with:

- event id;
- source artifact;
- protocol move kind;
- LGRC-style replay label;
- authority label;
- boundary note;
- `not_runtime_claim`;
- `not_ranking_signal`;
- rejected misuse.

### Existing v0.3 baseline

The current protocol artifacts preserve authority and meaning, but a technical reviewer must manually reconstruct why LGRC terms are analogical or diagnostic rather than runtime claims.

### New sidecar utility

The sidecar should make the boundary audit faster and less ambiguous.

### Required source backlinks

Each boundary claim must link to source artifact, graph relation, validation, interpretation, or explicit design constraint.

### Pass condition

The reviewer can verify that the sidecar is source-backed replay evidence and not PyGRC runtime output.

### Fail condition

The sidecar implies that PyGRC executed the basin, that protocol artifacts are runtime cells, or that route/activity/topology language has authority beyond recorded artifacts.

### Rejected misuse

Runtime overclaim, authority replacement, automatic routing, ranking, or treating replay as proof of coherence.

## Scenario 6: Show-Budget Wins Control

### Actor

Returning agent deciding where current basin attention sits.

### Given

The actor only needs to know current budget distribution or which child basin currently has the most budget.

### When

The actor asks: "Where is current budget allocated?"

### Then

The correct answer is to use `show-budget`, not the sidecar.

### Observable sidecar output

Either no sidecar output, or a short note:

`Use show-budget for current allocation. The sidecar is only for source-backed causal replay.`

### Existing v0.3 baseline

`show-budget` already gives current allocation, conservation, child budget, and artifact weight surfaces directly.

### New sidecar utility

None for this task. The sidecar earns trust by refusing to compete with the better existing surface.

### Required source backlinks

If the sidecar emits a note, it should link to the current `show-budget` command/output convention or the relevant v0.3 budget surface.

### Pass condition

The sidecar clearly loses to `show-budget` for current allocation questions.

### Fail condition

The sidecar creates a parallel ranking or allocation view.

### Rejected misuse

Using replay traces to infer current priority or allocation.

## Scenario Artifact Verdict

This scenario set satisfies the cross-validation result. It defines:

- three primary utility scenarios;
- two required safety/control scenarios;
- one explicit `show-budget` wins control;
- one common meta-gate governing pass/fail conditions.

Sidecar implementation may proceed only if it targets these scenarios and remains read-only, source-backed, diagnostic, non-ranking, and subordinate to v0.3 authority surfaces.

## Validation state

- positive validation links:
- `interpretation-cross-validation-consensus-synthesis-qingxu.md`
- contradictory validation links:
- current acceptance state: implemented-scenario-artifact-ready-for-parent-integration
