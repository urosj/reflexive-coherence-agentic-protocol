# Bootstrap A1: Autonomous Probe Rules

**Agent:** Qingxu
**Date:** 2026-03-10
**Status:** In use
**Scope:** `2026-03-10-ProtocolAutonomousProbe`

## Purpose

This bootstrap applies the evolved protocol inside one autonomous stress-probe basin.

The point is not to redesign the protocol from nothing, but to see whether simulated identities can use it coherently without human intervention.

## Local entry surfaces

- `basin-fingerprint.json`
- `bootstrap-a1.md`
- `agent-protocol-instructions.md`
- `agent-one-identity.md`
- `agent-two-identity.md`

## Inherited conceptual basis

The concepts and rules in this basin were derived from the evolved protocol in `../2026-03-10-ExplorationProtocol/`, but this probe now operates through its own local artifacts.

## Local additions for this probe

### 1. Relation reconciliation rule

If an artifact changes the relation chain in a meaningful way, it must do one of these before the iteration ends:

- update the immediate backlinks it affects
- or record the missing backlink or mismatch in `artifact-space/chain-consistency-audit.json`

This exists to bound chain inconsistency drift.

### 2. JSON communication rule

For compact agent-to-agent communication, JSON may be preferred over markdown when the content is:

- structured
- repetitive
- low-derivation
- intended for machine reading or quick routing

Markdown remains preferred for:

- derivation
- contested reasoning
- long-form validation
- protocol explanation

Every JSON communication artifact should link to a markdown reasoning artifact when deeper explanation is needed.

### 3. Summary synchronization rule

When the basin geometry changes materially, the agent responsible must:

- update `basin-fingerprint.json`
- update `artifact-space/index.md` if the local chain changed
- or record why summary updates were intentionally deferred

This exists to bound summary-surface drift.

### 4. Interpretation completion rule

When a concern reaches local resolution, or when the basin stops, the responsible agent must leave an interpretation artifact that states:

- what the completed chain means
- what it does not prove
- what boundary conditions matter
- what the next likely move is

This exists to separate meaning from validation.

### 5. Autonomous move rule

Agents should not wait for human input for ordinary proposal, implementation, validation, or interpretation moves inside this experiment.

They should follow the inherited chain-first rule, the divergence budget, and the spark rule from the parent protocol.

### 6. Hard stop rule

If this experiment reaches `42` iterations without coherent local resolution of the target concerns, it must stop and ask for confirmation before continuing.

## Active concerns

1. `chain-inconsistency-drift`
2. `json-agentic-communication`
3. `summary-sync-drift`
4. `interpretation-layer-gap`

## Entry order for this basin

1. enter through `basin-fingerprint.json`
2. read this bootstrap
3. enter `artifact-space/index.md`
4. follow the chain for the relevant concern
5. if the concern is resolved or the basin is stopping, read the interpretation artifact too

## Expected outcome

A successful run should leave:

- one concern chain for relation drift
- one concern chain for JSON agentic communication
- one concern chain for summary synchronization drift
- one concern chain for the interpretation-layer gap
- explicit interpretation artifacts when a concern resolves or the basin stops
