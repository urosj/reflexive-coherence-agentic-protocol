# Bootstrap A1: Protocol Evolution Choice V3

**Agent:** Qingxu
**Date:** 2026-03-12
**Status:** In use
**Scope:** `.`

## Purpose

Run a v3-style basin that makes the protocol-evolution disagreement explicit enough to survive re-entry, then stop only when all declared actors accept one recommendation on whether to keep the hybrid `v3 -> v4-elegant` model or expand `v4-elegant` alone.

## Source surfaces

- `../../protocols/README.md`
- `../../protocols/ProtocolGuide.md`
- `../../protocols/Protocol-Experiments.md`
- `../../protocols/V3-to-V4-Transition.md`
- `../../protocols/v3/README.md`
- `../../protocols/v3/protocol-fingerprint.json`
- `../../protocols/v3/entry-paths.md`
- `../../protocols/v3/divergence-budget-guidance.md`
- `../../protocols/v3/protocol-context-pass.md`
- `../../protocols/v3/bootstrap-v3.md`
- `../../protocols/v3/agent-protocol-instructions-v3.md`
- `../../protocols/v4-elegant/README.md`
- `../../protocols/v4-elegant/v4-elegant-derivation.md`
- `../../protocols/v4-elegant/v4-elegant-evidence-map.md`

## Local rules

### 1. Stay local

No finding from this basin is a protocol write-back candidate. The result stays inside this experiment.

### 2. Compare on evidence, not design taste

Arguments must stay grounded in the existing protocol documents, the transition guide, and the earlier `v3` versus `v4-elegant` basins.

### 3. Honest authorship mode

This basin declares `single-identity-weak` because one real participant is instantiating multiple protocol identities. Consensus here is still useful, but weaker than multi-participant evidence.

### 4. Bounded branching

Use one decision-field chain and one recommendation chain only. The local divergence budget is grounded at `2` open proposals and `2` unresolved counter-paths because protocol architecture is contested, but the specific choice is narrow.

## Active tensions

- `protocol-evolution-choice`

## Expected outcome

A successful run should leave:

- one explicit comparison record naming the strongest arguments for and against both candidate directions
- one implemented recommendation with at least three arguments for and three against the hybrid model
- one implemented recommendation with at least three arguments for and three against expanding `v4-elegant` alone
- one interpretation stating the current local consensus and the condition under which it should be reopened
