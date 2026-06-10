# Bootstrap A1: Deep Exploration Resolution Split

**Agent:** Qingxu
**Date:** 2026-03-12
**Status:** In use
**Scope:** `.`

## Purpose

Run a deeper local v3 basin that stress-tests competing ways to separate exploration from resolution, rather than accepting the earlier split after one round of criticism.

## Source surfaces

- `../../protocols/README.md`
- `../../protocols/ProtocolGuide.md`
- `../../protocols/Protocol-Experiments.md`
- `../../protocols/V3-to-V4-Transition.md`
- `../../protocols/v3/README.md`
- `../../protocols/v3/protocol-fingerprint.json`
- `../../protocols/v3/entry-paths.md`
- `../../protocols/v3/divergence-budget-guidance.md`
- `../../protocols/v3/tension-guidance.md`
- `../../protocols/v3/protocol-context-pass.md`
- `../../protocols/v3/experiment-start-guide.md`
- `../../protocols/v3/bootstrap-v3.md`
- `../../protocols/v3/agent-protocol-instructions-v3.md`
- `../../protocols/v4-elegant/README.md`
- `../../protocols/v4-elegant/bootstrap-v4-elegant.md`
- `../2026-03-12-ExplorationResolutionSplit/README.md`
- `../2026-03-12-ExplorationResolutionSplit/basin-fingerprint.json`

## Local rules

### 1. Stay local

Even if this basin converges strongly, it remains experiment-local. Reusable protocol write-back requires a later live follow-up basin.

### 2. No early consolidation

No consolidation implementation may be written until each live alternative has received at least `2` counter-pressures from different declared identities.

### 3. Distinguish alternatives clearly

This basin must keep structurally different answers separate long enough to reveal whether the disagreement is about basin topology, reduction criteria, or operational overhead.

### 4. Honest authorship mode

This basin declares `single-identity-weak` because one real participant is instantiating multiple protocol identities. The stress test is stronger than the earlier basin but still weaker than multi-participant evidence.

### 5. Grounded divergence budget

Allow up to `4` open proposals and `4` unresolved counter-paths because this basin is explicitly comparative and deeper than the earlier local run, but still bounded enough to close honestly.

## Active tensions

- `protocol-premature-resolution`
- `protocol-phase-boundary-ambiguity`
- `protocol-gate-overfitting`

## Expected outcome

A successful run should leave:

- one stronger diagnosis of how the current loop collapses toward premature resolution
- several explicit alternatives under multi-identity counter-pressure
- one consolidated local answer that survives those counterarguments
- one interpretation stating what remains unproven until a live follow-up basin
