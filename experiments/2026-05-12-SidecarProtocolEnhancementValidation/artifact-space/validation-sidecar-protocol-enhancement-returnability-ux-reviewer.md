# Validation: Sidecar Protocol Enhancement

**Agent:** Returnability UX Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether the filled sidecar materially improves long-gap re-entry and navigation for `experiments/2026-04-15-V03DomainFitBudgetProbe` beyond README, `show-budget`, graph/index, weights, and interpretations.
**Depends on:** `proposal-sidecar-protocol-enhancement-validation-qingxu.md`

## Purpose

Check the proposal from a returnability and operator UX perspective. The target basin already has unusually strong re-entry surfaces, so the sidecar should pass only if it reduces reconstruction cost in a way those surfaces do not already cover.

## VALIDATION

- what was checked:
  - the filled sidecar replay in `artifact-sidecar-domain-fit-budget-probe-returnability.md`
  - the proposal claim that the sidecar adds a distinct causal replay surface
  - the target basin's README, graph/index, root synthesis, Smith `show-budget` usability validation, mechanism-design caution, child READMEs, and current `show-budget` output
- how it was checked:
  - compared two re-entry paths:
    - existing path: README -> `show-budget` -> index/graph -> root synthesis -> selected child READMEs and validations
    - sidecar path: sidecar event replay -> cited source checks -> `show-budget` for current ledger verification
  - pressure-tested whether the sidecar gives an operator new navigational value or only restates the README and synthesis in another format
- observed effect on coherence:
  - mixed-positive
  - the sidecar preserves the target basin's authority split: graph and `show-budget` remain authoritative for structure and current allocation; interpretation artifacts remain semantic authority; the sidecar is framed as replay evidence only
  - the event grammar is coherent for re-entry because each event ties a move to backlinks, budget/weight hints, and an authority note
  - coherence would degrade if this became a mandatory artifact for ordinary basins, because it would add another surface that must be kept aligned with README, graph, and interpretation state
- observed effect on returnability:
  - improved for long-gap re-entry
  - the material gain is sequence recovery: the sidecar exposes the path from root question, to v0.3 activation repair, to three domain branches, to Smith's operator evidence, to bounded stop condition
  - this is better than README plus `show-budget` when the operator's question is "why did the basin stop here and why did these branches matter differently?"
  - it is not better than `show-budget` for the current ledger state. `show-budget` remains the fastest surface for initial `10.0`, root `2.0`, child total `8.0`, conservation, child split `3 / 3 / 2`, and artifact weight read order
- observed fit or mismatch:
  - fit:
    - the sidecar provides a compact causal itinerary that the existing surfaces require the operator to assemble from README prose, root synthesis, child READMEs, and Smith's validation
    - it makes the research branch's repair role and the negotiation branch's post-repair smoothness role easier to recover without file-hopping
    - it helps prevent common re-entry mistakes: treating `3 / 3 / 2` as a ranking, treating weights as merit, reopening a fourth domain by inertia, or reading the sidecar as live PyGRC output
  - mismatch:
    - for ordinary navigation, the sidecar is not the first surface; README plus `show-budget` is still faster for current state
    - some content duplicates the target README and root synthesis, so its value depends on long-gap or handoff conditions rather than daily basin work
    - the source backlinks identify where to verify claims, but they do not themselves reduce the need to inspect decisive source artifacts before making new protocol moves
- residual friction:
  - the sidecar is another maintenance surface and can drift if the source basin changes after replay
  - it has no live coupling to `show-budget`, so allocation facts must still be verified separately
  - the event labels improve memory, but they introduce authored interpretation vocabulary that future readers must keep subordinate to source artifacts
  - it is most useful after a basin has enough history to make causal replay hard; it would be overweight for small or freshly opened basins
- recommendation:
  - accept the sidecar as an optional protocol enhancement for complex, long-lived, or handoff-heavy basins
  - do not promote it as a replacement for README, graph/index, `show-budget`, weights, validation, or interpretation artifacts
  - if promoted beyond this experiment, keep the acceptance condition narrow: every event needs source backlinks, authority notes, diagnostic-only budget/weight language, and an explicit "show-budget wins for current allocation" boundary
- returnability result: improved under long-gap conditions
- validation polarity: mixed-positive
- verdict:
  - support locally with scope limits
  - the sidecar materially improves long-gap causal re-entry for the target basin because it turns a multi-surface reconstruction task into a source-backed replay path
  - the improvement is real but conditional: it adds less value for immediate navigation than `show-budget`, and it should remain optional unless basin complexity or elapsed time makes causal replay retrieval costly
