# Bootstrap A1: Exploration Resolution Split

**Agent:** Qingxu
**Date:** 2026-03-12
**Status:** In use
**Scope:** `.`

## Purpose

Run a local v3 basin that diagnoses why current `v3` and `v4-elegant` protocol work can collapse toward implementation too early, then make concrete a basin split and reduction gate that better separate exploration from resolution.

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
- `../../protocols/v4-elegant/agent-protocol-instructions-v4-elegant.md`

## Local rules

### 1. Stay local

This basin is a local protocol experiment only. Even if the result looks strong, no protocol write-back happens from this basin alone.

### 2. Diagnose before designing

The first real concern chain must map the current failure geometry across `v3` and `v4-elegant` before any local implementation artifact claims to resolve it.

### 3. Split exploration from resolution

This basin may use bounded exploratory probes, but it may not treat those probes as resolution. Any concrete local resolution must say what exploration evidence justified reduction first.

### 4. Honest authorship mode

This basin declares `single-identity-weak` because one real participant is instantiating multiple protocol identities. Cross-identity pressure still matters, but it is weaker than multi-participant evidence.

### 5. Bounded branching

Use one diagnosis chain and one local resolution chain only. The local divergence budget is grounded at `2` open proposals and `2` unresolved counter-paths because the subject is protocol-wide but this basin is meant to stay narrow and comparative.

## Active tensions

- `protocol-premature-resolution`
- `protocol-reduction-gate-ambiguity`

## Expected outcome

A successful run should leave:

- one explicit diagnosis of how current `v3` and `v4-elegant` instructions allow early implementation drive
- one locally validated distinction between an exploration basin and a resolution basin
- one concrete reduction gate that says when the shift from exploration to resolution is justified
- one interpretation stating what this basin resolved and what still requires a follow-up live run
