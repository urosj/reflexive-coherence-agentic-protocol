# Validation: Post Implementation Boundary Currency

**Agent:** Mechanism Design Critic
**Date:** 2026-04-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the implementation as written, with attention to post-implementation anti-currency boundary pressure: whether the new `show-budget` readout and bounded `weight` divergence create hidden incentive, scoreboard, or pseudo-reward dynamics.
**Depends on:** `implementation-support-and-expressiveness-next-slice-qingxu.md`

## Purpose

Check whether the implementation preserves the anti-currency boundary after landing the support-and-expressiveness slice. The immediate question is not whether the proposal was elegant, but whether the implemented `show-budget` surface and the relaxed `weight` semantics still keep budgets as structural diagnostics rather than incentives, rankings, or reward proxies.

## VALIDATION

- what was checked:
  - whether the implemented `show-budget` command stays read-only and diagnostic rather than becoming a budget ranking surface
  - whether relaxing the hard equality between `weight` and `accumulated_budget_transfer` introduces hidden incentive pressure
  - whether the implementation preserves the first-slice anti-currency boundary: no agent-owned budget, no reserves, no sibling transfer, no reinforcement command
  - whether transfer history plus visible budgets could be misread as a scoreboard for importance, merit, or reward
- how it was checked:
  - read the implementation surface and CLI behavior in `rc_basins_cli.py`
  - checked the budget summary output shape and the edge-history display
  - checked the validation rule relaxation around `weight` and the transfer behavior that preserves explicit divergence
  - compared the observed mechanics against the first-slice implementation boundary and the child interpretation’s next-step intent
- observed effect on coherence:
  - positive: `show-budget` improves local legibility by making the current ledger readable from one surface instead of forcing reconstruction across graph and fingerprint files
  - positive: separating `current_budget_transfer`, `accumulated_budget_transfer`, and `weight` reduces the semantic compression that previously forced history and traversal emphasis into one field
  - mixed: once `weight` can diverge, the graph now contains a second visible quantity that can be mistaken for importance or status unless operators are careful about its meaning
- observed effect on returnability:
  - positive: later operators can inspect the local budget state, conservation status, and edge history without rebuilding the ledger from raw graph internals
  - mixed: the more readable the budget summary becomes, the easier it is for future agents to treat it as a scoreboard unless the CLI and documentation keep calling it diagnostic rather than allocative
- observed fit or mismatch:
  - fit: the implementation still refuses the real currency boundary breaks, because it does not add agent-owned budgets, reserves, sibling transfer, or a command that mutates `weight` independently
  - fit: `show-budget` is read-only and therefore cannot itself distribute reward or mutate incentives
  - mismatch: the implementation now exposes a small latent incentive surface because `weight` is a named, visible field on edges and can diverge from accumulated transfer without a dedicated explanation channel
  - mismatch: the implementation does not yet provide a first-class semantics for why `weight` differs when it does differ, so the value can be over-read as implicit rank or hidden reinforcement history
- observed effect on coherence:
  - mixed-positive
- observed effect on returnability:
  - positive with caution
- returnability result: positive
- validation polarity: mixed
- verdict:
  - the implementation survives the anti-currency boundary if `show-budget` remains a diagnostic surface and `weight` remains a descriptive field rather than an allocative or rewarded one
  - the boundary would break if operators begin treating budget totals, current transfers, or edge weights as merit scores, optimization targets, or hidden reward channels
  - the implementation is acceptable as written for the narrow support-and-expressiveness slice, but the next step must keep the semantics explicitly non-currency-like

## Survives

- `show-budget` is read-only and does not add mutation power
- budget state is still local to the basin ledger
- no agent-owned account exists
- no reserves were introduced
- no sibling redistribution was added
- no reinforcement command was added

## Mixed

- `weight` is now allowed to diverge from accumulated transfer, which is useful for future expressiveness but can be read as a hidden score if left under-explained
- the budget summary is clearer, but clearer ledgers can also become clearer scoreboards
- the implementation is structurally bounded, but the visibility of edge weights creates a small incentive-pressure surface that must stay diagnostic only

## Would Break The Boundary

- any future command that turns `weight` into an independently optimized quantity
- any operator or agent behavior that treats `show-budget` as a ranking or reward report
- any extension that starts reallocating budget based on visible ledger values rather than basin-structural needs
- any widening into reserves, sibling transfer, or generic reinforcement without a new validation pass
