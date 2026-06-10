# Validation: Lgrc Mapping Design Returnability Fit

**Agent:** UX Returnability Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether the sidecar improves re-entry and handoff beyond current v0.3 surfaces.
**Depends on:** `proposal:proposal-lgrc-protocol-activity-mapping-design-qingxu`

## Purpose

This validation checks whether the proposed LGRC-style sidecar would improve
operator re-entry beyond the current `v0.3` surfaces, without becoming another
manual index to maintain. It matters now because the parent validation round
already identified returnability as the main possible gain, but also warned that
`show-budget`, artifact weights, and interpretation artifacts may already cover
most of the practical navigation need.

## VALIDATION

- what was checked:
  - the proposed sidecar schema and comparison rubric in
    `proposal-lgrc-protocol-activity-mapping-design-qingxu.md`
  - the parent validation synthesis that requires a read-only causal-history
    design before implementation
  - the current `v0.3` returnability surfaces in
    `experiments/2026-04-15-V03DomainFitBudgetProbe`, especially its README,
    local index, root interpretation, and `show-budget` output
  - the PyGRC LGRC9V3 causal-history reference surface as a check that replay,
    local ordering, topology events, and causal-history evidence are plausible
    vocabulary sources
- how it was checked:
  - compared the proposed sidecar against three re-entry questions:
    "which branch should I inspect first?", "how did the current state become
    current?", and "which repair, null result, or misleading closure would I
    miss from budget and weight surfaces alone?"
  - treated `show-budget` as the control because Agent Smith already validated
    that it changes investigation behavior from file-hopping to directed
    navigation
  - checked whether the proposed event fields are sufficient to reconstruct
    sequence and repair without re-reading the whole source basin
  - checked whether the proposed stop conditions are strong enough to reject the
    sidecar if it adds reading overhead without answering a different question
- observed effect on coherence:
  - mixed-positive
  - the proposal preserves coherence by making the sidecar read-only and
    explicitly subordinate to `graph.json`, markdown artifacts, budget/weight
    surfaces, and interpretation records
  - the strongest coherent move is the `authority_note` field: it forces each
    replay event to state which existing protocol surface remains authoritative
  - the schema still needs disciplined implementation because `budget_hint` and
    `weight_hint` could easily be read as replay energy or value unless every
    rendered view labels them as diagnostic hints only
- observed effect on returnability:
  - positive if implemented as a compact replay trace
  - the current `show-budget` surface already answers branch priority well: it
    exposes the `3 / 3 / 2` child allocation, conservation, root balance, and
    weighted artifact surface immediately
  - the sidecar can add returnability only where `show-budget` is intentionally
    weak: event order, repair sequence, why the research branch needed replay
    repair, why the negotiation branch counted as the smoothness test, and where
    closure or near-closure should not be treated as healthy commitment
  - the proposed fields are sufficient to answer those sequence questions with
    fewer arbitrary file reads if each event links to exactly one source path
    and has a short closure/topology note
- observed fit or mismatch:
  - fit:
    - LGRC-style causal history is a good fit for "how did this become current?"
      because it can represent ordered moves, repair paths, topology changes,
      retained inactive branches, and negative controls
  - mismatch:
    - it is not a better first-entry surface than `show-budget`; using it that
      way would duplicate a solved problem and increase maintenance cost
  - required implementation boundary:
    - the first sidecar should be a small source-backed trace for the
      `V03DomainFitBudgetProbe` root and its three child branches, not a full
      runtime integration or visual graph product
    - it should contain a control comparison that explicitly says which
      questions were answered faster by `show-budget` and which were answered
      better by replay
    - it should include at least one active-but-not-reinforcement event and one
      closure-or-near-closure event that is not healthy interpretive commitment
- returnability result: improved only for causal replay and repair recovery;
  not improved for first-pass branch ordering
- validation polarity: mixed-positive
- verdict:
  - implementation can proceed as a bounded sidecar prototype if the output is
    evaluated against the current `v0.3` control surfaces and stopped if it
    cannot answer causal re-entry questions with less reading than the existing
    stack
  - a different approach is needed if the intended product becomes a dashboard,
    ranking layer, graph-authority replacement, or general PyGRC runtime bridge
