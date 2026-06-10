# Proposal: V0 3 Domain Fit Budget Test Qingxu

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Test `rc-basins-cli v0.3` against a real theory-facing comparison problem by using the domain-fit paper as the semantic substrate and asking whether bounded budgets improve legibility, prioritization, and returnability without collapsing into scorekeeping.
**Depends on:** `../../theory/papers/2026-04-domain-fit-for-basin-based-protocols.md`

## Purpose

Open a real `v0.3` usage test instead of a synthetic ledger demo. The point is to pressure the budget layer on actual semantic work: compare domain applicability claims, see whether `v0.3` helps structure that comparison, and watch whether budget differentiates the strongest example domains or stays flat and decorative. That comparison should happen across real child explorations, not only across one parent note.

## PROPOSAL

- proposed continuation:
  - use [2026-04-domain-fit-for-basin-based-protocols.md](../../../theory/papers/2026-04-domain-fit-for-basin-based-protocols.md) as the semantic basis for a real `v0.3` test basin
  - upgrade this basin to `0.3` after validation establishes the test shape
  - treat this parent basin as the comparison and orchestration layer
  - open one child refinement basin per selected candidate domain so each domain can be explored in full rather than reduced to a single flat comparison note
  - allocate and transfer budget across those child basins while evaluating the candidate domains named in the paper
  - use the ledger not as a score system for agents, but as a structural trace of where the basin commits more attention
  - run the test in two layers:
    - first-layer test:
      - does `v0.3` improve usability and geometry preservation inside this domain-comparison problem?
    - second-layer test:
      - when multiple candidate domains are present, does budget pressure reveal a best example set, or does the ledger stay too flat to differentiate them meaningfully?
- why this over alternatives:
  - a synthetic example would only prove that the commands run
  - this domain-fit paper already contains multiple candidate domains with uneven strength, real tradeoffs, and clear room for prioritization pressure
  - that makes it a better first `v0.3` test because the ledger has something real to differentiate
  - using separate domain subbasins prevents the comparison from staying shallow
  - it also gives the parent ledger a real parent-child redistribution problem instead of a decorative allocation problem
  - it also lets the basin compare `v0.3` against the established non-budgeted comparison style already present in the paper
- expected effect on coherence:
  - if `v0.3` helps, domain comparisons should become easier to inspect as an evolving parent-child structure rather than only as a static ranked note
  - budget allocation should make committed structural attention visible without converting the basin into a currency game
  - transfers to child domain basins should make narrowing and deepening more explicit when one domain emerges as the stronger test case
- expected effect on returnability:
  - later readers should be able to see not only which domains were discussed, but where the basin actually concentrated attention and why
  - `show-budget` should make the current comparative state recoverable from one surface instead of forcing reconstruction across multiple artifacts
- likely validation questions:
  - does the budget layer actually help distinguish stronger and weaker domain fits, or does it merely restate judgments already visible in the prose?
  - do per-domain child basins create enough real differentiation pressure to justify transfers, or does the comparison still stay too flat?
  - does visible budget drift into scoreboard language when multiple candidate domains compete for attention?
  - is the basin easier to re-enter with the ledger than it would be under a plain `v0.2` comparison structure?

## Validation state

- implementation links:
  - `implementation-root-budget-activation-qingxu.md`
- positive validation links:
  - `validation-root-budget-activation-boundary-qingxu-qingxu.md`
  - `validation-root-comparison-engineering-engineer.md`
  - `validation-root-comparison-legibility-ux-engineer.md`
  - `validation-root-comparison-conservation-mathematician.md`
  - `validation-root-comparison-analogy-physicist.md`
  - `validation-root-comparison-incentives-game-theorist.md`
  - `validation-root-comparison-graph-differentiation-graph-science-expert.md`
  - `validation-root-comparison-scale-stability-complex-systems-theorist.md`
  - `validation-root-comparison-currency-mechanism-design-critic.md`
  - `validation-root-comparison-governance-protocol-governance-critic.md`
- contradictory validation links:
- current acceptance state: supported-local
