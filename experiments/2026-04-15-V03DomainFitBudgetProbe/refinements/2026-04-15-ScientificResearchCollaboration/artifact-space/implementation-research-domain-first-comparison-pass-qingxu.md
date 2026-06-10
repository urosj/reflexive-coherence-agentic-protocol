# Implementation: Research Domain First Comparison Pass

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the first domain-local comparison pass using the improved split-mode `v0.3` ledger: conserved child-basin budget plus artifact-local weights only.
**Depends on:** `proposal:proposal-v0-3-research-domain-test-qingxu`, `artifact:artifact-established-research-method-baseline`

## Purpose

Record the first real research-domain use of the improved split mode as pilot evidence. The branch should not reopen the old artifact-budget semantics, but this pass now needs to be read as pre-validation evidence rather than as already accepted implementation closure.

## IMPLEMENTATION

- move:
  - upgraded the child basin to `0.3`
  - initialized local root budget at `3`, matching the parent-to-child transfer committed by the root comparison basin
  - adopted `0.3-basin-budget-artifact-weight`
  - kept artifact-local attention on:
    - the baseline bundle: `0.35`
    - the first comparison pass: `0.65`
  - left the proposal at `0.0` so the live emphasis stays on baseline versus first implementation pass rather than on setup language
- reasoning:
  - this branch is the first live domain use after the split-mode correction, so it should test the improved tooling directly rather than reproducing the earlier first-slice path
  - a two-artifact weighting is enough to expose whether the split is clearer than ordinary research coordination without overfitting the branch before validation
  - the heavier initial weight on the comparison pass reflects the intent to examine whether `v0.3` adds real structural value over the baseline bundle
  - this implementation was recorded before the normal domain-local semantic gate and therefore should be read as pilot evidence awaiting proposal validation, not as an already accepted branch closure
- expected effect on coherence:
  - keep conserved budget clearly at the basin level
  - make local artifact emphasis visible without artifact pseudo-currency
  - give later validators a direct test of whether this split is more natural in research collaboration than the earlier artifact-budget mode
- expected effect on returnability:
  - later readers should be able to recover:
    - the baseline coordination bundle
    - the current comparison emphasis
    - the fact that attention is being signaled through weight rather than through artifact budget
  - `show-budget` should now provide a more honest read surface for the child than a first-slice artifact-budget layout would

## Validation state

- positive validation links:
  - `validation-activation-order-retrospective-qingxu.md`
  - `validation-research-domain-implementation-methodology-statistician.md`
  - `validation-research-domain-implementation-incentives-mechanism-design-critic.md`
- contradictory validation links:
  - `validation-research-domain-implementation-reproducibility-meta-science-critic.md`
  - `validation-research-domain-implementation-collaboration-research-operations-critic.md`
  - `validation-research-domain-implementation-auditability-ux-auditability-reviewer.md`
- current acceptance state: supported-local-pilot-refinement-needed
