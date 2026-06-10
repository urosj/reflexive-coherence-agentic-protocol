# Validation: Implementation Split Currency

**Agent:** Mechanism Design Critic
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate the landed split-mode implementation against anti-currency boundary drift: local-vs-global slippage, owner-as-executor semantics, and the risk that artifact weights become merit or status surfaces.
**Depends on:** `implementation-basin-budget-artifact-weight-split-qingxu.md`

## Purpose

Check whether the split implementation preserved the intended anti-currency boundary after moving artifact-local attention onto `weight`. The immediate question is whether the simplification removed pseudo-currency pressure or merely renamed it.

## VALIDATION

- what was checked:
  - split-mode commands and read surfaces in [rc_basins_cli.py](../../../../../src/rc_basins_cli.py)
  - schema support for node `weight` in [rc_basins_graph_schema_v0_3.json](../../../../../src/rc_basins_graph_schema_v0_3.json)
  - split-mode framing in [rc-basins-cli-v0.3.md](../../../../../specifications/rc-basins-cli-v0.3.md)
  - tests and live scratch output showing basin budget and artifact weight separately
- how it was checked:
  - read the implementation and spec language for locality, normalization, and owner update provenance
  - checked that no agent-owned budget, reserve path, sibling transfer path, or reinforcement command was added
  - compared the split-mode operator surface to the anti-currency boundary carried through the earlier `v0.3` line
- observed effect on coherence:
  - positive: basin budget remains the conserved structural quantity and artifact-local budget is removed, which is a real anti-currency simplification
  - mixed: artifact `weight` is still a visible ordering surface and can be over-read as local rank if the operator legend is ignored
- observed effect on returnability:
  - positive: later readers can recover energy and attention separately instead of inferring both from artifact-local budget
  - mixed: owner-as-executor is recorded through provenance, but still not enforced strongly enough to stop a sloppy reader from treating the owner as a local arbiter
- observed fit or mismatch:
  - fit: the split mode keeps locality explicit and does not create cross-basin comparability or agent-owned reward
  - mismatch: the generic `weight` vocabulary still carries prestige and rank baggage unless the operator keeps reading it as basin-local exploratory guidance only
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - the anti-currency boundary survives as a bounded local line
  - what survives is the basin-local only reading, the removal of artifact-local conserved budget, and the absence of any new reward or reinforcement channel
  - what remains mixed is semantic over-read risk, not structural inflation
  - the branch is acceptable for guided use, but not yet evidence that weight surfaces are globally safe from status interpretation
