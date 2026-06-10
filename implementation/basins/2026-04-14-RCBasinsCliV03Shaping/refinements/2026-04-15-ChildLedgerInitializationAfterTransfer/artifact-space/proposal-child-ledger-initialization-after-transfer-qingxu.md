# Proposal: Child Ledger Initialization After Transfer

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Shape the bounded split-mode rule for synchronizing a child basin's internal ledger when a parent root transfers budget into or out of that child.
**Depends on:** [proposal-split-mode-descendant-budget-transfer-qingxu.md](../../2026-04-15-SplitModeDescendantBudgetTransfer/artifact-space/proposal-split-mode-descendant-budget-transfer-qingxu.md)

## Purpose

The previous split-mode descendant-transfer repair restored the parent ledger, but it left child-ledger initialization as a separate operator step. The experiment now shows that this leaves a structurally visible mismatch: the parent ledger records committed basin budget while the child still reports `Initial Budget: None` and `Root Basin: 0.0`.

## PROPOSAL

- proposed continuation:
  - in `0.3-basin-budget-artifact-weight`, extend `transfer-budget` so it synchronizes the child basin's local ledger when the transferred endpoint is a real child basin root
  - on inbound root->child transfer:
    - if the child basin has no `initial_budget`, auto-seed it with the transferred amount
    - if the child basin already has an initialized ledger, add the transferred amount to both `initial_budget` and the child root node budget
  - on outbound child->root transfer:
    - subtract the amount from the child root node budget
    - subtract the amount from the child `initial_budget`
    - reject the pull if the child root node budget cannot cover it
  - keep artifact-local `weight` untouched
  - do not widen into sibling transfer, reserve logic, or artifact-budget restoration
- why this over alternatives:
  - leaving initialization manual keeps the model visibly split across parent and child even after a real transfer
  - auto-seeding only on actual transfer is narrower than adding a new always-on child bootstrap rule
  - mutating the child root only on pull keeps local conservation explicit instead of hiding a withdrawal across descendants
- expected effect on coherence:
  - parent and child ledgers should stop disagreeing about whether the child has an active funded basin state
  - split mode keeps basin budgets on basins and artifact weights on artifacts
  - local conservation remains checkable because child `initial_budget` changes with real parent transfers
- expected effect on returnability:
  - a re-entrant operator can read both parent and child as the same live activity geometry
  - descendant basins stop looking semantically active but budget-empty after legitimate parent commitment
- likely validation questions:
  - does changing child `initial_budget` on later transfers preserve clean conservation semantics?
  - is pull behavior still honest when a child has already redistributed some of its local budget further downward?

## Validation state

- implementation links:
  - `implementation-child-ledger-sync-transfer-path-qingxu.md`
- positive validation links:
  - `validation-child-ledger-sync-engineering-engineer.md`
  - `validation-child-ledger-sync-conservation-mathematician.md`
  - `validation-child-ledger-sync-currency-mechanism-design-critic.md`
  - `validation-child-ledger-sync-legibility-ux-engineer.md`
- contradictory validation links:
- current acceptance state: implementation-candidate-local
