# Validation: Implementation Split Legibility

**Agent:** UX Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the landed split-mode implementation for operator legibility: command surface, `show-budget` output, and the distinction between conserved basin budget and local artifact weight.
**Depends on:** `implementation-basin-budget-artifact-weight-split-qingxu.md`

## Purpose

Check whether the split implementation is understandable enough for guided operators to use without reconstructing the ledger by hand. The question is whether the new surface is a real legibility gain, not just a renamed internal structure.

## VALIDATION

- what was checked:
  - split-mode command names and help surface in [rc_basins_cli.py](../../../../../src/rc_basins_cli.py)
  - split-mode user guidance in [rc-basins-cli-v0.3.md](../../../../../specifications/rc-basins-cli-v0.3.md)
  - `show-budget` display expectations in tests and a live scratch-basin run
- how it was checked:
  - read the command sequence and display formatting
  - compared the split-mode read surface against the older mixed artifact-budget framing
  - checked whether a guided operator could see basin energy and artifact attention from one readout
- observed effect on coherence:
  - positive: the split makes the operator model cleaner than the older mixed-budget line because it visibly separates conserved basin budget from artifact-local weight
  - positive: `show-budget` now surfaces the artifact weight layer directly instead of forcing reconstruction from graph internals
  - mixed: `weight = 0` and owner-only updates are still easy to misread without the surrounding explanatory legend
- observed effect on returnability:
  - positive: a guided operator can now recover the two-layer state quickly from the CLI
  - mixed: the model is understandable, but not yet self-evident to an unguided reader because the field name `weight` still carries generic graph-language baggage
- observed fit or mismatch:
  - fit: command names and readouts match the intended split closely enough for guided use
  - mismatch: the implementation still depends on operator discipline to read zero-state and local guidance correctly
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - the split implementation survives as a legible guided-use surface
  - what survives is the read-only combined ledger view and the clearer basin-vs-artifact distinction
  - what remains mixed is self-explanation, not usability under guidance
  - the branch should proceed, but keep one short canonical legend attached to the split semantics
