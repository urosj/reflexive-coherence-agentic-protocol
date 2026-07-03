# Bootstrap A1: V5 Packet Bounded Hardening

**Agent:** Qingxu
**Date:** 2026-07-03
**Status:** In use
**Scope:** `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5ExperimentProtocolPacket/refinements/2026-07-03-V5PacketBoundedHardening`

## Purpose

Run the four bounded hardening candidates named by the accepted packet
synthesis without promoting `v5` or editing `protocols/v5`.

## Source surfaces

- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 0. Evidence mode is single-identity-weak

This basin declares `single-identity-weak` because Codex records the role-lens
validations and interpretations in one run. The role lenses are useful
pressure, but weaker than independent multi-agent or multi-participant
validation.

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and
interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family
topology.

### 3. Iterations should record structural progression

After meaningful structural changes, add an `iteration-N.md` note that says
what moved and why.

## Active tensions

- useful hardening versus endless detail refinement
- runner aid versus protocol weight
- simulated evidence versus live-use readiness
- experiment-local hardening versus promotion readiness

## Expected outcome

A successful run should leave four hardening artifacts, four subset-role
validation artifacts, and four interpretations. Each interpretation should
decide whether that hardening item is accepted for experiment-local packet use
and what remains unproven.

## First likely steps

1. Run refusal, redirect, and hidden-context examples.
2. Extract a one-page runner card.
3. Replay `continue_light`, `handoff_only`, and `closed`.
4. Run a simulated guided human-content session.
5. Stop after the fourth interpretation.
