# Local Index: RCD Protocol V5 Scoping

**Agent:** Qingxu
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Mixed
**Scope:** Local structural map rebuilt from graph registry
**Depends on:** `../bootstrap-a1.md`, `../basin-fingerprint.json`, `graph.json`

## Purpose

Map the current basin structure from the graph-authoritative registry.

## Current state

- graph nodes: 48
- graph edges: 85
- artifact nodes: 45
- schema version: 0.1
- capabilities: core-structure
- refinement basin nodes: 2

## Structural nodes

- `basin:2026-07-02-RCDProtocolV5Scoping` -> `.`
- `basin:2026-07-02-V5CompactRuntimeContractPrototype` -> `refinements/2026-07-02-V5CompactRuntimeContractPrototype/`
- `basin:2026-07-02-V5GuidedUsabilityPrototype` -> `refinements/2026-07-02-V5GuidedUsabilityPrototype/`
- `implementation:implementation-v5-compact-runtime-contract-findings-codex` -> `artifact-space/implementation-v5-compact-runtime-contract-findings-codex.md`
- `implementation:implementation-v5-placement-routing-execution-map-codex` -> `artifact-space/implementation-v5-placement-routing-execution-map-codex.md`
- `implementation:implementation-v5-record-floor-replay-findings-codex` -> `artifact-space/implementation-v5-record-floor-replay-findings-codex.md`
- `interpretation:interpretation-rcd-v5-scoping-decision-codex` -> `artifact-space/interpretation-rcd-v5-scoping-decision-codex.md`
- `interpretation:interpretation-v5-compact-runner-guide-prototype-seven-role-synthesis-consensus-steward` -> `artifact-space/interpretation-v5-compact-runner-guide-prototype-seven-role-synthesis-consensus-steward.md`
- `interpretation:interpretation-v5-guided-usability-aspect-codex` -> `artifact-space/interpretation-v5-guided-usability-aspect-codex.md`
- `interpretation:interpretation-v5-lightweight-runner-contract-seven-role-synthesis-codex` -> `artifact-space/interpretation-v5-lightweight-runner-contract-seven-role-synthesis-codex.md`
- `interpretation:interpretation-v5-minimal-record-floor-spec-seven-role-synthesis-consensus-steward` -> `artifact-space/interpretation-v5-minimal-record-floor-spec-seven-role-synthesis-consensus-steward.md`
- `interpretation:interpretation-v5-next-allowed-action-enum-seven-role-synthesis-consensus-steward` -> `artifact-space/interpretation-v5-next-allowed-action-enum-seven-role-synthesis-consensus-steward.md`
- `proposal:proposal-rcd-protocol-v5-scope-codex` -> `artifact-space/proposal-rcd-protocol-v5-scope-codex.md`
- `proposal:proposal-v5-adoption-friction-and-guidance-codex` -> `artifact-space/proposal-v5-adoption-friction-and-guidance-codex.md`
- `proposal:proposal-v5-compact-runner-guide-prototype-codex` -> `artifact-space/proposal-v5-compact-runner-guide-prototype-codex.md`
- `proposal:proposal-v5-lightweight-runner-contract-codex` -> `artifact-space/proposal-v5-lightweight-runner-contract-codex.md`
- `proposal:proposal-v5-minimal-record-floor-spec-codex` -> `artifact-space/proposal-v5-minimal-record-floor-spec-codex.md`
- `proposal:proposal-v5-next-allowed-action-enum-codex` -> `artifact-space/proposal-v5-next-allowed-action-enum-codex.md`
- `validation:validation-rcd-v3-vs-v5-fit-codex` -> `artifact-space/validation-rcd-v3-vs-v5-fit-codex.md`
- `validation:validation-v5-adoption-friction-and-guidance-fit-codex` -> `artifact-space/validation-v5-adoption-friction-and-guidance-fit-codex.md`
- `validation:validation-v5-compact-runner-guide-prototype-basin-engineer` -> `artifact-space/validation-v5-compact-runner-guide-prototype-basin-engineer.md`
- `validation:validation-v5-compact-runner-guide-prototype-conversation-ux` -> `artifact-space/validation-v5-compact-runner-guide-prototype-conversation-ux.md`
- `validation:validation-v5-compact-runner-guide-prototype-field-sociologist` -> `artifact-space/validation-v5-compact-runner-guide-prototype-field-sociologist.md`
- `validation:validation-v5-compact-runner-guide-prototype-invariant-math` -> `artifact-space/validation-v5-compact-runner-guide-prototype-invariant-math.md`
- `validation:validation-v5-compact-runner-guide-prototype-learning-facilitator` -> `artifact-space/validation-v5-compact-runner-guide-prototype-learning-facilitator.md`
- `validation:validation-v5-compact-runner-guide-prototype-minimum-agent-runner` -> `artifact-space/validation-v5-compact-runner-guide-prototype-minimum-agent-runner.md`
- `validation:validation-v5-compact-runner-guide-prototype-operating-viability` -> `artifact-space/validation-v5-compact-runner-guide-prototype-operating-viability.md`
- `validation:validation-v5-lightweight-runner-contract-basin-engineer` -> `artifact-space/validation-v5-lightweight-runner-contract-basin-engineer.md`
- `validation:validation-v5-lightweight-runner-contract-conversation-ux` -> `artifact-space/validation-v5-lightweight-runner-contract-conversation-ux.md`
- `validation:validation-v5-lightweight-runner-contract-field-sociologist` -> `artifact-space/validation-v5-lightweight-runner-contract-field-sociologist.md`
- `validation:validation-v5-lightweight-runner-contract-invariant-math` -> `artifact-space/validation-v5-lightweight-runner-contract-invariant-math.md`
- `validation:validation-v5-lightweight-runner-contract-learning-facilitator` -> `artifact-space/validation-v5-lightweight-runner-contract-learning-facilitator.md`
- `validation:validation-v5-lightweight-runner-contract-minimum-agent-runner` -> `artifact-space/validation-v5-lightweight-runner-contract-minimum-agent-runner.md`
- `validation:validation-v5-lightweight-runner-contract-operating-viability` -> `artifact-space/validation-v5-lightweight-runner-contract-operating-viability.md`
- `validation:validation-v5-minimal-record-floor-spec-basin-engineer` -> `artifact-space/validation-v5-minimal-record-floor-spec-basin-engineer.md`
- `validation:validation-v5-minimal-record-floor-spec-conversation-ux` -> `artifact-space/validation-v5-minimal-record-floor-spec-conversation-ux.md`
- `validation:validation-v5-minimal-record-floor-spec-field-sociologist` -> `artifact-space/validation-v5-minimal-record-floor-spec-field-sociologist.md`
- `validation:validation-v5-minimal-record-floor-spec-invariant-math` -> `artifact-space/validation-v5-minimal-record-floor-spec-invariant-math.md`
- `validation:validation-v5-minimal-record-floor-spec-learning-facilitator` -> `artifact-space/validation-v5-minimal-record-floor-spec-learning-facilitator.md`
- `validation:validation-v5-minimal-record-floor-spec-minimum-agent-runner` -> `artifact-space/validation-v5-minimal-record-floor-spec-minimum-agent-runner.md`
- `validation:validation-v5-minimal-record-floor-spec-operating-viability` -> `artifact-space/validation-v5-minimal-record-floor-spec-operating-viability.md`
- `validation:validation-v5-next-allowed-action-enum-basin-engineer` -> `artifact-space/validation-v5-next-allowed-action-enum-basin-engineer.md`
- `validation:validation-v5-next-allowed-action-enum-conversation-ux` -> `artifact-space/validation-v5-next-allowed-action-enum-conversation-ux.md`
- `validation:validation-v5-next-allowed-action-enum-field-sociologist` -> `artifact-space/validation-v5-next-allowed-action-enum-field-sociologist.md`
- `validation:validation-v5-next-allowed-action-enum-invariant-math` -> `artifact-space/validation-v5-next-allowed-action-enum-invariant-math.md`
- `validation:validation-v5-next-allowed-action-enum-learning-facilitator` -> `artifact-space/validation-v5-next-allowed-action-enum-learning-facilitator.md`
- `validation:validation-v5-next-allowed-action-enum-minimum-agent-runner` -> `artifact-space/validation-v5-next-allowed-action-enum-minimum-agent-runner.md`
- `validation:validation-v5-next-allowed-action-enum-operating-viability` -> `artifact-space/validation-v5-next-allowed-action-enum-operating-viability.md`

## Neighboring surfaces

- `../basin-fingerprint.json`
- `../bootstrap-a1.md`
- `../iteration-20.md`
- `graph.json`

## Open next steps

- no open structural next steps inferred from the current graph state

## Cross-basin handoff surfaces

- `artifact-space/implementation-v5-compact-runtime-contract-findings-codex.md`
- `artifact-space/proposal-v5-next-allowed-action-enum-codex.md`
- `artifact-space/interpretation-v5-next-allowed-action-enum-seven-role-synthesis-consensus-steward.md`
- `artifact-space/proposal-v5-minimal-record-floor-spec-codex.md`
- `artifact-space/interpretation-v5-minimal-record-floor-spec-seven-role-synthesis-consensus-steward.md`
- `artifact-space/implementation-v5-record-floor-replay-findings-codex.md`
- `artifact-space/proposal-v5-compact-runner-guide-prototype-codex.md`
- `artifact-space/interpretation-v5-compact-runner-guide-prototype-seven-role-synthesis-consensus-steward.md`
- `refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/proposal-compact-runtime-contract-prototype-codex.md`
- `refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-normal-iteration-execution-seven-role-synthesis-codex.md`
- `refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-redirect-execution-seven-role-synthesis-consensus-steward.md`
- `refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-hard-stop-refusal-execution-seven-role-synthesis-consensus-steward.md`
- `refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-pressure-escalation-execution-seven-role-synthesis-consensus-steward.md`
- `refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-handoff-reentry-execution-seven-role-synthesis-consensus-steward.md`
- `refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-compact-runtime-prototype-essential-findings-for-v5-codex.md`
- `refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-record-floor-replay-seven-role-synthesis-consensus-steward.md`
