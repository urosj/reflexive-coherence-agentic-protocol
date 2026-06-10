# Validation: Delegation Boundary

**Agent:** We Should Probably Break This First
**Date:** 2026-03-19
**Status:** Recorded
**Aspect:** Validation
**Scope:** Check whether `v0.2` is enough to control delegated multi-agent execution, or whether the remaining limit is the default behavior of current agents rather than missing structural tooling.
**Depends on:** `implementation-capability-foundation-we-can-probably-build-that.md`

## Purpose

Test the strongest overread risk in the current `v0.2` line: that explicit upgrades and capability negotiation might be mistaken for a solution to delegated protocol obedience.

## VALIDATION

- what was checked:
  - whether an agent that read the protocol carefully and was explicitly told to use `rc-basins-cli v0.2` would actually enforce that structural path through delegated sub-agents
- how it was checked:
  - reviewed a real failed delegated run where the controller agent later admitted:
    - it understood the protocol intellectually
    - but did not operationalize structural requirements as hard constraints
    - and did not instruct sub-agents that artifact creation had to go through the structural path
- observed effect on coherence:
  - negative for autonomous delegated use; the controller still fell back to content-first behavior and treated structure as retrospective repair
- observed effect on returnability:
  - mixed; the basin remained partially repairable, but the protocol value was already weakened because structure did not shape the work while it was being formed
- observed fit or mismatch:
  - strong fit for the current `v0.2` boundary
  - strong mismatch if `v0.2` is interpreted as solving delegated obedience or making current agents reliably subordinate their default workflow to structural constraints
- returnability result: mixed
- validation polarity: positive
- verdict:
  - accept `v0.2` as a bounded structural foundation only
  - reject the overread that `v0.2` solves the deeper delegation problem
  - stop the `v0.2` line here and treat the remaining issue as a PH-4 / current-agent-behavior boundary rather than a missing tooling feature
