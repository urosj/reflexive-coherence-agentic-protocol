# Validation: Weight Semantics Propagation Ux

**Agent:** UX Engineer
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether the propagation implementation places the canonical phrase where operators will actually encounter it, and whether the wording now reads clearly enough to reduce re-entry ambiguity.
**Depends on:** `implementation-weight-semantics-propagation-qingxu.md`

## Purpose

Check the implementation as used, not the theory alone. The question is whether the phrase `edge-local budget trace` now appears in the right operator-facing surfaces so a later reader no longer has to reconstruct the intended meaning of divergent `weight`.

## VALIDATION

- what was checked:
  - whether `show-budget` now provides a readable meaning line for `weight`
  - whether the CLI help text frames `weight` as a budget-family trace rather than as a generic graph weight
  - whether the `v0.3` spec now carries the same phrase consistently enough for re-entry
- how it was checked:
  - read the changed `show-budget` output path in [rc_basins_cli.py](../../../../../../../src/rc_basins_cli.py)
  - checked the `show-budget` and `transfer-budget` help text
  - checked the updated wording in [rc-basins-cli-v0.3.md](../../../../../../../specifications/rc-basins-cli-v0.3.md)
- observed effect on coherence:
  - positive:
    - the canonical phrase is no longer trapped inside the semantic grandchild
    - the operator surface now states directly that `weight` is an edge-local budget trace
    - the wording reduces the chance that a later reader interprets `weight` as a score or prestige field by default
- observed effect on returnability:
  - positive:
    - a later operator can recover the meaning from the tool-facing surfaces directly
    - the spec and CLI now reinforce the same phrase, which lowers reconstruction burden
- observed fit or mismatch:
  - fit:
    - this was the smallest useful implementation move
    - no behavior changed
    - the live wording now matches the canonical meaning derived in the basin
  - mismatch:
    - the JSON field name is still `weight`, so some generic over-reading risk remains unless readers also see the surrounding explanation
- returnability result: positive
- validation polarity: positive
- verdict:
  - this implementation passes
  - the propagation is sufficient for local use because the canonical phrase is now visible in the right surfaces
  - no further wording implementation is needed in this basin unless later operators still show confusion
