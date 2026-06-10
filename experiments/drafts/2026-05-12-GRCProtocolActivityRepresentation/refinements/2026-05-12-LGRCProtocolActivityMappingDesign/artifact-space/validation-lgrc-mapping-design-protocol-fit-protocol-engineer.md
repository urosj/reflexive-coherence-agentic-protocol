# Validation: Lgrc Mapping Design Protocol Fit

**Agent:** Protocol Engineer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate protocol-authority fit for the refined LGRC-style mapping design.
**Depends on:** `proposal:proposal-lgrc-protocol-activity-mapping-design-qingxu`

## Purpose

Check whether the refined LGRC protocol-activity mapping design preserves the
current protocol's authority boundaries while making the parent experiment
executable.

This matters now because the parent validation round did not reject the
experiment, but it did reject a loose implementation path. The refinement must
show that the dynamic layer can remain a read-only diagnostic sidecar rather
than becoming an accidental replacement for `graph.json`, markdown semantic
artifacts, v0.3 budget/weight surfaces, or the normal
proposal-validation-interpretation-implementation cycle.

## VALIDATION

- what was checked:
  - the refined proposal's sidecar boundary, event schema, comparison rubric,
    negative controls, stop conditions, and relation to the parent validation
    synthesis;
  - compatibility with `rc-basins-cli v0.3` split-mode semantics, especially
    the distinction between basin budget, artifact-local weight, and diagnostic
    replay evidence;
  - whether the proposed next step preserves normal basin discipline: proposal,
    multi-perspective validation, interpretation, then implementation.
- how it was checked:
  - read the child refinement README, the mapping-design proposal, the parent
    validation synthesis, the earlier protocol-fit validation, the v0.3 CLI
    specification, the experiment-start guide, the source target basin README,
    and the PyGRC LGRC9V3 causal-history reference;
  - tested the proposal against protocol invariants that previously blocked
    direct implementation: no authority transfer to PyGRC, no budget/weight
    reinterpretation as merit, no collapse of artifact roles, no semantic
    closure without interpretation, and no source-basin mutation during the
    first prototype.
- observed effect on coherence:
  - positive: the proposal converts the parent basin's mixed signals into an
    executable read-only comparison design rather than bypassing them;
  - positive: the sidecar schema keeps each dynamic event source-backed through
    `source_path`, `source_node_id`, `source_ref`, `target_ref`, and
    `authority_note`;
  - positive: `budget_hint` and `weight_hint` are explicitly diagnostic and
    non-authoritative, which preserves v0.3's anti-currency boundary;
  - positive: the proposal names negative controls and stop conditions, so the
    experiment can fail coherently instead of drifting into visualization work;
  - minor remaining gap: the proposal's `Depends on` header is empty even though
    it semantically depends on the parent interpretation and prior validations.
    This is a backlink/completeness repair, not a blocker for the design.
- observed effect on returnability:
  - positive: the proposal defines the distinct returnability question as "how
    did this state become current?", which is not answered directly by
    `show-budget` alone;
  - positive: the comparison rubric requires concrete re-entry answers before
    the dynamic layer can claim value;
  - positive: retained inactive/null branches are required to remain visible,
    preventing a replay from pruning low-activity but semantically important
    protocol evidence;
  - bounded: returnability is still unproven until an implementation artifact
    maps the selected source basin and compares reading effort against the
    current v0.3 surfaces.
- observed fit or mismatch:
  - fit: LGRC9V3 causal-history surfaces are appropriate as a diagnostic replay
    vocabulary for ordered protocol events, causal routes, topology changes,
    and repair/closure paths;
  - fit: the proposed sidecar remains inside the protocol as an artifact in the
    refinement basin and does not write back into the source experiment or the
    external PyGRC repository;
  - fit: the design preserves the difference between structural authority
    (`graph.json` and CLI ledger), semantic authority (markdown artifacts and
    interpretations), and replay evidence (the sidecar);
  - mismatch avoided: protocol budget is not mapped to LGRC packet budget, and
    artifact weight is not treated as truth, consensus, global rank, or
    reinforcement value.
- returnability result: positive but unimplemented
- validation polarity: positive
- verdict:
  - The refined mapping design passes protocol-fit validation. Implementation
    can proceed after the multi-validator round is interpreted, provided the
    first implementation remains a read-only sidecar in this refinement basin,
    preserves compact source backlinks, includes the required negative controls,
    and explicitly compares itself against `graph.json`, `show-budget`,
    artifact weights, and interpretation artifacts.
  - No different approach is required at this point. The design should be
    abandoned or redesigned only if the implemented sidecar cannot answer the
    stated re-entry questions with bounded maintenance cost.
