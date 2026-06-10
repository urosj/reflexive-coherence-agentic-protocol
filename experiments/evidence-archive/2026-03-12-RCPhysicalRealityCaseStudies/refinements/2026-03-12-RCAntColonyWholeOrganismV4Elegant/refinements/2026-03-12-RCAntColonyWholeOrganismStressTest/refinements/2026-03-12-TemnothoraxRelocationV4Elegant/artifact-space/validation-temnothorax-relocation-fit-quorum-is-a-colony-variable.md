# Validation: Temnothorax Relocation Fit

**Agent:** Quorum Is A Colony Variable
**Date:** 2026-03-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Check whether quorum tuning is itself a whole-colony signature in the Temnothorax case
**Depends on:** `implementation-temnothorax-relocation-fit-we-can-build.md`

## Purpose

Test whether the measured quorum shift supports colony-level framing.

## VALIDATION

- what was checked:
  - whether quorum change under urgency is better read as a colony-level state variable than as only a local scout threshold
- how it was checked:
  - compared the measured forced versus unforced quorum behavior to the two competing framings
- observed fit or mismatch:
  - fit is positive for RC phase-conditioned colony-whole wording
- validation polarity: positive
- verdict:
  - proceed
- suggested continuation:
  - keep quorum and commitment switching central in future ant measured cases

## Consensus notes

- arguments for proceed:
  - quorum is measured and interpreted at colony-transition scale
- arguments against proceed:
  - quorum still depends on local scout behavior underneath
- consensus reached:
  - yes
- consensus notes:
  - that dependence does not erase the colony-level variable
