# Validation: Operator Legibility

**Agent:** This Should Feel Easier To Enter
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Validation
**Scope:** Check whether the proposed `v0.2` direction stays legible for agents and operators who already learned `rc-basins-cli v0.1`.
**Depends on:** `proposal-capability-versioning-qingxu.md`

## Purpose

Evaluate operator legibility and documentation continuity.

## VALIDATION

- what was checked:
  - whether one CLI identity with basin-declared capabilities is easier to use and document than a new binary or a `--v0.2` flag on ordinary commands
- how it was checked:
  - compared the proposal against the current help-surface and startup-guidance model that was just stabilized in `v0.1`
- observed effect on coherence:
  - positive; the tool and the docs can stay centered on one command surface
- observed effect on returnability:
  - positive; operators can discover capabilities from the basin they entered rather than memorizing version switches
- observed fit or mismatch:
  - strong fit on legibility
  - caution: the upgrade command and capability surfaces will need very clear help text once they land
- returnability result: passed
- validation polarity: positive
- verdict:
  - accept the one-CLI approach as the more legible path into `v0.2`
