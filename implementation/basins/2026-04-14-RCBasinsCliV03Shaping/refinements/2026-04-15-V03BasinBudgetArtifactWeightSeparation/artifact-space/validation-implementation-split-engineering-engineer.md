# Validation: Implementation Split Engineering

**Agent:** Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the landed split-mode implementation for engineering correctness: split-ledger adoption, artifact-weight mutation, proportional normalization, compatibility with `0.3-first-slice`, and live operator behavior.
**Depends on:** `implementation-basin-budget-artifact-weight-split-qingxu.md`

## Purpose

Check whether the bounded basin-budget / artifact-weight split is actually executable as implemented, rather than only semantically attractive. The immediate question is whether the new commands, schema support, and operator surface hold together without breaking the older `0.3-first-slice` line.

## VALIDATION

- what was checked:
  - `adopt-artifact-weight-split`, `set-artifact-weight`, and `normalize-artifact-weights` in [rc_basins_cli.py](../../../../../src/rc_basins_cli.py)
  - split-mode schema support in [rc_basins_graph_schema_v0_3.json](../../../../../src/rc_basins_graph_schema_v0_3.json)
  - operator sequence and wording in [rc-basins-cli-v0.3.md](../../../../../specifications/rc-basins-cli-v0.3.md)
  - split-mode tests in [test_rc_basins_cli.py](../../../../../src/tests/test_rc_basins_cli.py)
  - a fresh scratch-basin run of the documented sequence: create -> upgrade -> add artifact -> adopt split -> init budget -> set weight -> show-budget
- how it was checked:
  - read the implementation code paths and the split-mode tests
  - confirmed the old `0.3-first-slice` path remains present and separately gated
  - exercised the documented split-mode command surface on a new temporary basin rather than mutating this parent refinement basin itself
- observed effect on coherence:
  - positive: the implementation cleanly separates conserved basin budget from artifact-local weight and rejects artifact-budget allocation once split mode is active
  - positive: split adoption zeroes artifact budgets and moves artifact-local attention onto node `weight` without disturbing root budget state
  - mixed: the parent refinement basin itself remains a `0.1` structural record, so the implementation is validated through code paths, tests, and a scratch basin rather than by converting this basin into a live split-mode example
- observed effect on returnability:
  - positive: the split commands and `show-budget` make the two-layer model re-enterable enough for guided use
  - mixed: the meaning of normalization is still an explicit operator action, not a self-running lifecycle transition
- observed fit or mismatch:
  - fit: the new split-mode commands, schema fields, spec, and tests are internally consistent
  - fit: `0.3-first-slice` compatibility is preserved rather than retroactively broken
  - mismatch: owner-only semantics remain provenance-level rather than enforcement-level, and the parent basin is still a record of the implementation rather than the implementation's own live demo basin
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - the landed split mode survives engineering validation as a bounded implementation
  - what survives is the split ledger itself: conserved basin budgets, writable artifact weights, explicit normalization, and compatibility with the older first-slice path
  - what remains mixed is lifecycle and governance explicitness, not command correctness
  - the branch should proceed as supported local implementation for guided use
