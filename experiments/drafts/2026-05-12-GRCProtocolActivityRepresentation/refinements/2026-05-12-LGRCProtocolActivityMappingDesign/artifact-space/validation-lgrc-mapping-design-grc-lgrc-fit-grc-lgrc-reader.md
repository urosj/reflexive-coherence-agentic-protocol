# Validation: Lgrc Mapping Design Grc Lgrc Fit

**Agent:** GRC LGRC Reader
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether the proposed read-only LGRC-style causal-history sidecar is faithful to PyGRC/LGRC9V3 boundaries, whether the schema is sufficient for implementation, and whether GRC9V3 should remain a baseline vocabulary guardrail rather than the first activity substrate.
**Depends on:** `proposal:proposal-lgrc-protocol-activity-mapping-design-qingxu`

## Purpose

This validation checks whether the refinement proposal resolves the parent basin's GRC/LGRC mixed signal. The parent validation accepted LGRC9V3 only if the experiment became an explicit lowering into a source-linked causal-history artifact, not a direct equivalence between protocol artifacts and PyGRC runtime cells.

It matters now because implementation should not start until the substrate, schema, and claim boundary are clear enough to avoid semantic drift.

## Validation stance

- target artifact(s):
  - `proposal-lgrc-protocol-activity-mapping-design-qingxu.md`
  - parent `validation-grc-protocol-activity-representation-grc-lgrc-fit-grc-lgrc-reader.md`
  - PyGRC `LGRC9V3-CausalHistory-ReferenceGuide.md`
  - PyGRC `examples/lgrc9v3/README.md`
  - PyGRC `examples/grc9v3/README.md`
- validation question:
  - is the proposed LGRC-style sidecar the right bounded substrate for protocol activity replay, and is its schema faithful enough to implement without claiming runtime equivalence?
- why this validation matters now:
  - the child basin exists specifically to decide whether the parent mixed-positive signal can be resolved into implementation, redesign, or abandonment.

## INTENT

- tension:
  - LGRC9V3 has the right causal-history shape for protocol activity replay, but PyGRC's runtime semantics are mechanical and must not be confused with markdown protocol semantics.
- target artifact or relation:
  - the proposed sidecar schema and comparison rubric.
- success condition:
  - implementation can proceed as a read-only protocol-activity sidecar whose events are source-linked, replay ordered, semantically annotated, and explicitly non-authoritative.

## BOUNDARY

- invariants:
  - `graph.json` remains the protocol structural authority.
  - markdown artifacts remain the semantic authority.
  - v0.3 budgets and artifact weights remain local protocol guidance surfaces.
  - the sidecar is diagnostic replay evidence only.
  - GRC/LGRC terms are used as constrained modeling vocabulary, not as proof of runtime equivalence.
- hard no:
  - do not run a PyGRC runtime and claim that protocol artifacts are GRC cells.
  - do not treat protocol budget as LGRC packet budget.
  - do not equate protocol interpretation with LGRC identity acceptance, collapse, or reabsorption.
  - do not let a visualization or event trace overrule recorded protocol interpretation.
- allowed probes:
  - create a markdown or JSON sidecar in this refinement basin.
  - lower selected source-basin events into LGRC-style causal-history records.
  - compare the sidecar against `graph.json`, `show-budget`, artifact weights, and interpretation artifacts.
  - use GRC9V3 only as baseline terminology for synchronous-state contrast.

## VALIDATION

- what was checked:
  - whether LGRC9V3 causal-history is the right first substrate for protocol activity replay.
  - whether GRC9V3 should remain baseline vocabulary only.
  - whether the proposed event schema is sufficient to preserve PyGRC boundaries and protocol authority.
  - whether the proposal's negative controls and stop conditions are strong enough to prevent overclaiming.
- how it was checked:
  - compared the child proposal against the parent GRC/LGRC validation's required lowering fields.
  - compared proposed sidecar fields against PyGRC's implemented LGRC9V3 surfaces: packet ledger, deterministic event queue, local clocks/proper-time evidence, topology event replay, causal spark diagnostics, and checkpoint/telemetry evidence.
  - compared GRC9V3 example surfaces against the activity-replay use case to determine whether synchronous runtime vocabulary is sufficient.
  - checked current v0.3 protocol semantics to keep budget/weight, structural authority, and semantic interpretation distinct from LGRC mechanical quantities.
- positive invariant(s) checked:
  - LGRC9V3 is a better fit than GRC9V3 for "how did this state become current?" because it is event/queue/history oriented rather than only synchronous-step oriented.
  - the proposed sidecar schema includes the minimum fields needed for safe lowering: local event id, replay order, source path, source node id, move kind, source/target refs, optional route, budget/weight hints, closure annotation, topology annotation, and authority note.
  - the schema correctly makes budget and weight optional diagnostic hints, not packet budget or coherence truth.
  - the proposal uses GRC9V3 as baseline vocabulary and comparison guardrail, not as the main substrate.
  - the proposal requires explicit comparison against existing v0.3 surfaces instead of assuming the dynamic layer is useful.
- negative invariant(s) checked:
  - the schema still does not make the sidecar an executable LGRC9V3 runtime artifact; this is correct, but the implementation must keep labels like "LGRC-style" or "LGRC-inspired" unless a later runtime adapter is separately validated.
  - `closure_annotation` must not imply LGRC identity acceptance, collapse, or reabsorption unless the event explicitly says it is only a protocol-level interpretation.
  - `topology_annotation` must not imply PyGRC mechanical expansion or refinement packet transport; it should mean protocol topology changed or a child/refinement boundary opened.
  - `route` must remain a protocol activity route, not a claim that an LGRC causal flux route was computed.
  - `budget_hint` and `weight_hint` must not participate in LGRC conservation equations.
- observed effect on coherence:
  - positive if implemented as proposed: the sidecar can preserve a coherent activity path through proposal, validation, repair, refinement, interpretation, and closure without replacing the protocol graph.
  - the refinement resolves the main parent-level GRC/LGRC mismatch by replacing direct concept equivalence with explicit lowering metadata.
  - remaining coherence risk is vocabulary leakage: implementers must keep "protocol event", "LGRC-style event", and "PyGRC runtime event" distinct in labels and legends.
- observed effect on returnability:
  - mixed-positive.
  - LGRC9V3 causal-history vocabulary is well suited to returnability because later agents can inspect ordered events, source links, route hints, topology-change annotations, and closure annotations.
  - Returnability is not proven until the sidecar is compared against the current v0.3 surfaces on the source basin.
  - The sidecar should help most where `show-budget` exposes present allocation but not the causal path by which the current basin state became current.
- observed fit or mismatch:
  - best fit:
    - protocol activity lowered into source-backed LGRC-style causal-history events.
    - child/refinement creation represented as protocol topology-change annotation.
    - interpretation represented as protocol-level closure or settlement annotation.
    - budget/weight represented as local diagnostic trace fields.
  - main mismatch:
    - a true PyGRC runtime would require cells, coherence state, packet budgets, route policies, local-update behavior, topology integration gates, and replay validation over mechanical events. The proposed sidecar does not and should not claim that.
  - substrate decision:
    - LGRC9V3 causal-history is the right first substrate vocabulary for this experiment.
    - GRC9V3 should remain the synchronous baseline and terminology guardrail.
    - direct PyGRC runtime integration should remain deferred until after a successful sidecar comparison.
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - proceed to implementation of the read-only sidecar design.
  - The refined proposal is faithful enough because it treats LGRC9V3 as causal-history vocabulary and evidence structure, not as a direct runtime equivalence. It resolves the parent GRC/LGRC blocker sufficiently for a bounded implementation against `experiments/2026-04-15-V03DomainFitBudgetProbe`.
  - Implementation should be blocked only if it cannot keep every event source-linked, cannot preserve authority notes compactly, or starts treating protocol budget/weight as LGRC packet/coherence quantities.

## Suggested implementation constraints

- Use file labels such as `lgrc-style-protocol-activity-sidecar` rather than `lgrc-runtime-output`.
- Add a short legend distinguishing:
  - protocol structural authority;
  - protocol semantic interpretation;
  - v0.3 budget/weight traces;
  - LGRC-style dynamic replay evidence.
- Include at least one event whose graph activity is not reinforcement.
- Include at least one closure or near-closure event that is not healthy interpretive commitment.
- Include at least one low-activity or inactive retained branch so the sidecar does not silently prune semantically important null paths.
- Compare the sidecar to existing v0.3 surfaces before any future runtime adapter is proposed.

## Consensus notes

- arguments for proceed:
  - the proposal now contains the lowering schema the parent GRC/LGRC validation requested.
  - LGRC9V3's implemented surface is specifically event-history, packet, queue, topology-replay, and checkpoint oriented, which matches protocol activity replay better than synchronous GRC9V3 alone.
  - the authority boundaries are explicit enough for a bounded implementation.
- arguments against proceed:
  - the sidecar remains a manually lowered diagnostic artifact, not PyGRC execution.
  - readers may still over-read LGRC terms unless the implementation legend is strict.
- consensus reached:
  - proceed as a bounded, read-only LGRC-style causal-history sidecar; do not proceed to runtime integration.
- consensus notes:
  - the correct claim is "this sidecar borrows LGRC9V3 causal-history structure to represent protocol activity." The incorrect claim would be "the protocol basin has been executed as LGRC9V3."
