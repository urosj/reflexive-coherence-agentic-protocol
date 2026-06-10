# Validation: Implementation Split Conservation

**Agent:** Mathematician
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the landed split-mode implementation for conservation sharpness and deterministic executable rules: basin-only conserved totals, proportional normalization, zero preservation, and tie behavior.
**Depends on:** `implementation-basin-budget-artifact-weight-split-qingxu.md`

## Purpose

Check whether the split-mode math is now sufficiently explicit to execute without hidden ambiguity. The question is not whether the semantics were attractive in design space, but whether the implementation now preserves conservation and deterministic local ordering cleanly enough for use.

## VALIDATION

- what was checked:
  - split-mode budget accounting in [rc_basins_cli.py](../../../../../src/rc_basins_cli.py)
  - split-mode schema fields in [rc_basins_graph_schema_v0_3.json](../../../../../src/rc_basins_graph_schema_v0_3.json)
  - normalization and display expectations in [rc-basins-cli-v0.3.md](../../../../../specifications/rc-basins-cli-v0.3.md)
  - split-mode tests in [test_rc_basins_cli.py](../../../../../src/tests/test_rc_basins_cli.py)
- how it was checked:
  - read the code paths for `dynamic_geometry_summary`, `normalize-artifact-weights`, and split-mode validation
  - checked that tracked totals exclude artifact weights in split mode
  - checked that normalization is proportional, all-zero input remains all zero, and display order is deterministic
- observed effect on coherence:
  - positive: basin-only conservation is executable and sharp, because split-mode tracked totals are computed over basin nodes only
  - positive: proportional normalization is deterministic and preserves zero values without inventing nonzero mass
  - mixed: tie handling is deterministic in display order, but its provenance is still implicit in code rather than carried as a first-class semantic record
- observed effect on returnability:
  - positive: later readers can distinguish conserved basin energy from non-conserved artifact ordering cleanly
  - mixed: `weight = 0` is operationally preserved but still relies on the surrounding legend to disambiguate inactive, archived, and merely unselected readings
- observed fit or mismatch:
  - fit: the split implementation finally makes the conservation boundary mathematically cleaner than the earlier mixed artifact-budget model
  - mismatch: the normalization trigger is explicit CLI action rather than a deeper lifecycle rule, so deterministic math still depends on operator choice of when to invoke it
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - the core split-mode math survives
  - what survives is basin-only conservation, zero-preserving proportional normalization, and deterministic local ordering
  - what remains mixed is semantic explicitness around tie provenance and zero-state reading, not the arithmetic itself
  - the branch is acceptable as a bounded implementation, with legibility cautions still carrying real work
