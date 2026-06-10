# Validation: Split Weight Surface Retrospective

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Record the split-mode weight-surface miss exposed after proposal interpretation: the basin state advanced, but the local artifact weight surface stayed on the earlier baseline-versus-pilot emphasis and left validations plus interpretation at `0.0`.
**Depends on:** `interpretation-research-domain-proposal-validation-synthesis-qingxu.md`

## Purpose

Capture the process gap explicitly and connect it to a tooling improvement so later split-mode runs are less likely to leave stale local guidance weights after a major phase change.

## VALIDATION

- what was checked:
  - whether the current split-mode weight surface still matched the live semantic state after proposal interpretation
  - whether validation and interpretation artifacts were intentionally archived or simply never reweighted
  - whether the branch needed a protocol/tooling response rather than only an ad hoc manual fix
- how it was checked:
  - read the current `show-budget` surface after interpretation
  - compared the active branch state against the recorded weights
  - checked whether interpretation and validation artifacts had any non-zero local share after becoming the live support surfaces
- observed effect on coherence:
  - negative:
    - the semantic state advanced to supported-local proposal fit
    - the weight surface did not advance with it
    - that left the branch still reading as baseline-versus-pilot implementation only
  - positive:
    - the miss is easy to localize and explain
    - it reveals a real split-mode discipline rule rather than random noise
- observed effect on returnability:
  - mixed:
    - the basin still remained readable because the interpretation existed
    - but the explicit weight surface was stale, so re-entrants would read old attention geometry after a major phase change
- observed fit or mismatch:
  - fit:
    - split mode correctly exposed the problem instead of hiding it
  - mismatch:
    - the owner advanced the semantic branch but did not explicitly reweight the now-live validation and interpretation surfaces
- returnability result: positive after recording the miss, but stale before repair
- validation polarity: mixed-positive
- verdict:
  - what survives:
    - split-mode weighting remains useful precisely because stale surfaces are visible rather than implicit
  - what breaks:
    - any assumption that semantic progression automatically updates local attention geometry
  - what remains unproven:
    - whether a simple warning is enough, or whether later work will need an explicit reweight-current-phase helper
  - local rule:
    - after a major phase change in split mode, the owner must explicitly reweight the currently live surfaces or intentionally confirm that zero-weight archival is still desired
