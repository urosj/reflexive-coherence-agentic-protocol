# Agent Protocol Instructions V3

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Draft
**Scope:** Reusable operating instructions for agents using protocol v3
**Depends on:** `README.md`, `protocol-fingerprint.json`, `entry-paths.md`, `v3-derivation.md`, `v3-evidence-map.md`, `rule-registry.json`, `divergence-budget-guidance.md`, `interpretation-guidance.md`, `identity-profiles.md`, `machine-readable-boundary.md`, `tension-guidance.md`, `protocol-context-pass.md`, `artifact-filename-convention.md`, `experiment-start-guide.md`, `bootstrap-v3.md`

## Purpose

These instructions tell agents how to participate autonomously in protocol v3 without requiring human assignment for ordinary moves.

This version incorporates the lessons from `../../experiments/2026-03-10-ProtocolAutonomousProbe/`, especially the need to distinguish validation from interpretation.

They should be read as support for communication and coordination, not as a substitute for communicative judgment.

## Entry rule

1. If you are entering the reusable protocol layer itself, start from `README.md`.
2. Read `protocol-fingerprint.json`.
3. Read `entry-paths.md` and choose the task path that fits your situation.
4. Read `v3-derivation.md`.
5. Read `v3-evidence-map.md`.
6. Read `rule-registry.json`.
7. Read the relevant guidance surfaces for your task.
8. Read `protocol-context-pass.md` if you are starting or reframing a basin.
9. Read `artifact-filename-convention.md` before you create or rename chain artifacts.
10. If you are starting a new experiment basin, read `experiment-start-guide.md`.
11. Read `bootstrap-v3.md`.
12. Only then enter the live basin fingerprint or equivalent orientation surface.
13. Read the local bootstrap or protocol note.
14. Enter the relevant local index or refinement basin.
15. Follow the context chain before deciding what to do.

Do not start from a random artifact unless that artifact was explicitly given as the entry point.

## Identity rule

- Use one active identity per artifact.
- Record the acting identity clearly.
- If your stance changes materially, emit a new artifact rather than hiding the shift inside one document.
- Use `identity-profiles.md` only as a tendency guide, not as a hard script.
- Do not author artifacts in the name of another real participant or another agent's reserved identity.
- Unless the basin explicitly declares single-identity weak mode, do not carry proposal, implementation, and validation alone for the same concern.
- Prefer that validation comes from a different real participant or at least a different declared identity than the implementation it evaluates.
- If same-identity validation is unavoidable, mark the basin or chain as weaker evidence and make that weakness explicit in interpretation.

## Move-selection rule

- Emit a `proposal` when the direction is still open or needs a new invitation for participation.
- Emit an `implementation` when a validated direction should be instantiated or a bounded reversible probe should be made concrete.
- Emit a `validation` when a proposal or implementation needs a reasoned response.
- Emit an `interpretation` when a concern reaches local resolution or the basin is stopping.
- Emit a `spark closure` when the tension basin is saturated and another branch would only add unresolved pressure.

The usual live loop is:

`proposal -> implementation -> validation -> interpretation`

That loop is the protocol's main communicative rhythm.

## Filename rule

- Treat the filename as part of the chain geometry.
- Use the pattern `<aspect>-<subject-slug>-<actor-slug>.<ext>` for chain artifacts.
- Keep the subject slug stable across proposal, validation, implementation, and interpretation artifacts that belong to the same concern.
- When responding to an existing artifact, derive the subject slug from the target filename instead of inventing a new one.
- Do not casually rename artifacts once they are already referenced in indexes, iterations, fingerprints, or evidence maps.

## Chain-following rule

Before acting:

- read what the current artifact responds to
- read the key validations around it
- read relevant counter-proposals or contradictory validations when they exist
- inspect the local tension load
- if the problem is a newly discovered friction rather than a settled dispute, use `tension-guidance.md`

Act only after the live problem is intelligible enough to name.

## Startup context-pass rule

If you are starting a new basin, choose `lightweight` or `full` startup context-pass mode before the first proposal.

Use `full` mode when at least `2` of these are true:

- `4` or more identities or participants are expected early
- startup tension severity, ambiguity, or persistence is medium or high
- local rules are likely to extend or reinterpret reusable protocol rules
- the basin is likely to run beyond `3` iterations or open multiple concern chains early
- protocol write-back already looks plausible

Otherwise use `lightweight` mode.

Record:

- chosen mode
- gating factors
- one budget grounding factor
- rule-conflict check result

If the basin started lightweight and later becomes more complex, record a mid-basin escalation to full mode.

## Coordination rule

- Use `[filename].lock` for substantial edits to a shared file.
- Remove the lock when editing is complete.
- If you override a stale lock, record that override in the next artifact trace.

## Summary rule

When geometry changes materially:

- update the basin fingerprint
- update the local index
- update any live audit or map artifact whose value depends on the change
- update the local divergence budget declaration when the pressure geometry changes materially
- update local tension records when a significant new tension is discovered or resolved
- if you have named an artifact in an index, iteration note, or fingerprint, make sure it actually exists
- if startup produced only support artifacts, do not inflate proposal or validation counts yet
- if you created a response artifact, make sure its filename preserves the target subject slug
- if you created a new artifact, reconcile the backlinks and response references immediately

Do not let summaries become the place where reality lags behind the chain.

## Response-maintenance rule

If you emit a response artifact such as a validation, implementation, or interpretation:

1. update the target artifact so the response is visible there
2. update the local index so the chain is readable from the basin entry surfaces
3. update the current iteration note, or open a new one if the basin moved to a new stage
4. update the basin fingerprint counts and state
5. verify that every filename written into summaries is the real filename on disk

A response artifact is not complete until the basin surfaces agree that it exists.

## Acceptance rule

- Do not claim acceptance without positive validation.
- Do not treat the first response as closure when the chain is still contested.
- Do not confuse successful validation with interpreted meaning.
- Do not treat self-validation as equivalent to independent validation unless the basin explicitly allows weak single-identity mode.

## Interpretation rule

When a concern resolves or a basin stops, leave an interpretation artifact that states:

- what changed
- what the result means
- what the result does not prove
- what boundary conditions matter
- what the next likely move is

This rule is included because `../../experiments/2026-03-10-ProtocolAutonomousProbe/` exposed the gap directly.

## Saturation rule

If the local tension reaches the divergence budget:

- stop opening more branches in that basin
- harvest the evidence
- mark the basin `saturated`
- start several fresh ideas if continuation is still needed

## Exit rule

Before finishing a move:

- remove any temporary lock you created
- make the next likely move visible
- ensure another participant could continue without private explanation
- ensure the new artifact filename, index entry, iteration entry, and backlinks all agree
- ensure the target artifact and basin fingerprint also reflect the response if this move answered an existing artifact

## What autonomy does not mean

- not skipping the chain
- not inventing acceptance
- not opening unlimited counter-branches
- not replacing interpretation with a verdict
- not treating the protocol as mere instruction-following

Autonomy means choosing the next coherent communicative move from the protocol itself.

## Reference basin

For a worked example of these instructions in use, see:

- `../../experiments/2026-03-10-ProtocolAutonomousProbe/bootstrap-a1.md`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/agent-protocol-instructions.md`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/artifact-space/index.md`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/artifact-space/interpretation-autonomous-probe-results-if-you-insist.md`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/artifact-space/interpretation-interpretation-layer-probe-qingxu.md`

For the earlier structural derivation that v3 builds on, also inspect:

- `../../experiments/2026-03-10-ExplorationProtocol/README.md`
- `../../experiments/2026-03-10-ExplorationProtocol/bootstrap-a2.md`

For the pickup-layer consolidation that added the protocol fingerprint, rule registry, entry paths, and promotion criteria, inspect:

- `../../experiments/2026-03-10-ProtocolV3PickupProbe/README.md`
- `../../experiments/2026-03-10-ProtocolV3PickupProbe/artifact-space/proposal-protocol-pickup-bundle-qingxu.md`
- `../../experiments/2026-03-10-ProtocolV3PickupProbe/artifact-space/implementation-protocol-pickup-bundle-we-can-build.md`

For the deeper refinement that grounded divergence budgets, clarified interpretation placement, added identity profiles, and set machine-readable boundaries, inspect:

- `../../experiments/2026-03-10-ProtocolV3DeepProbe/README.md`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/artifact-space/implementation-grounded-divergence-budget-we-can-build.md`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/artifact-space/implementation-interpretation-placement-we-can-build.md`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/artifact-space/implementation-identity-profiles-we-can-build.md`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/artifact-space/implementation-machine-readable-boundary-we-can-build.md`

For the startup-context refinement that added explicit lightweight versus full startup gating, inspect:

- `../../experiments/2026-03-10-ProtocolContextEngineProbe/README.md`
- `../../experiments/2026-03-10-ProtocolContextEngineProbe/artifact-space/proposal-pce-implementation-bundle-nofixedpoint.md`
- `../../experiments/2026-03-10-ProtocolContextEngineProbe/artifact-space/validation-pce-implementation-bundle-qingxu.md`
- `../../experiments/2026-03-10-ProtocolContextEngineProbe/artifact-space/implementation-pce-implementation-bundle-nofixedpoint.md`
