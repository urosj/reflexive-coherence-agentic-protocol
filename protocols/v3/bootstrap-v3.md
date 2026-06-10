# Bootstrap V3: Shared Protocol Rules

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Draft
**Scope:** Reusable protocol bootstrap

## Purpose

This bootstrap captures the current reusable protocol shape after the early protocol basins, the autonomous probe, the pickup probe, and the deep probe.

It is meant as a portable protocol surface rather than an experiment-local artifact.

It should be understood as a communication and coordination bootstrap for open probing, not as a top-down control document.

It should be read after `README.md`, `protocol-fingerprint.json`, `entry-paths.md`, `v3-derivation.md`, `v3-evidence-map.md`, and `rule-registry.json`, not as a standalone source of truth.

## Evidence base

This version derives from:

- `../../experiments/2026-03-10-ExplorationProtocol/bootstrap-a2.md`
- `../../experiments/2026-03-10-ExplorationProtocol/agent-protocol-instructions.md`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/bootstrap-a1.md`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/agent-protocol-instructions.md`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/artifact-space/interpretation-autonomous-probe-results-if-you-insist.md`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/artifact-space/interpretation-interpretation-layer-probe-qingxu.md`
- `../../experiments/2026-03-10-ProtocolV3PickupProbe/artifact-space/implementation-protocol-pickup-bundle-we-can-build.md`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/artifact-space/implementation-grounded-divergence-budget-we-can-build.md`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/artifact-space/implementation-interpretation-placement-we-can-build.md`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/artifact-space/implementation-identity-profiles-we-can-build.md`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/artifact-space/implementation-machine-readable-boundary-we-can-build.md`
- `../../experiments/2026-03-10-ProtocolContextEngineProbe/artifact-space/implementation-pce-implementation-bundle-nofixedpoint.md`

The key accumulated evidence is:

- validation alone is not enough; a coherent basin also needs explicit interpretation
- reusable pickup needs dedicated orientation surfaces
- some protocol rules need meta-guidance about how they should be grounded and applied

## Core concepts

- `proposal`: an invitation for participation in a possible continuation
- `implementation`: an artifact that instantiates a path in the shared field
- `validation`: an artifact that evaluates whether a proposal or implementation is coherent, useful, and fit for reinforcement
- `interpretation`: an artifact that states what a completed chain means, what it does not prove, and what should follow
- `communication loop`: the core cycle of proposal -> action / implementation -> validation -> interpretation
- `context chain`: the minimum linked artifact path needed to reconstruct the live tension before acting
- `relation trace`: the visible bidirectional chain of what an artifact responds to and what responds to it
- `primary basin`: the main directory or scope participants should enter first
- `refinement basin`: a denser local region that deserves its own navigable subdirectory
- `basin fingerprint`: a summary surface, preferably machine-readable when metric-dominant, that lowers re-entry cost without replacing the chain
- `tension`: any obstruction to information flow strong enough to matter for the basin
- `identity profile`: an optional, non-binding description of an identity's default pressures and likely tendencies
- `machine-readable boundary`: the declared line between compact parseable surfaces and explanation-heavy reasoning surfaces
- `tension load`: the amount of unresolved branching around one named tension
- `spark closure`: a controlled end to a saturated basin, followed by new starts from harvested evidence
- `context pass`: a bounded startup process that records enough context before the first proposal to reduce startup drift

## Core rules

### 1. Chain-first rule

Do not choose the next move from one artifact alone when the surrounding chain is needed to understand the live problem.

Participants should re-enter through the best orientation surface, then follow the local chain before acting.

### 2. Bidirectional relation rule

Artifacts should record both:

- what they respond to
- what responds to them

Links are part of the protocol geometry, not secondary documentation.

### 3. Aspect distinction rule

Proposal, implementation, validation, and interpretation are distinct aspects.

They should not be collapsed into one rhetorical artifact when the distinction matters for returnability.

Taken together, they form the protocol's main communication loop rather than a static artifact taxonomy.

### 4. Interpretation completion rule

When a concern reaches local resolution, or when a basin stops, an interpretation artifact should state:

- what the completed chain means
- what it does not prove
- what boundary conditions matter
- what the next likely move is

This rule is promoted into v3 directly from `2026-03-10-ProtocolAutonomousProbe`.

Interpretation remains an aspect by default unless repeated density justifies species-level treatment.

### 5. Summary synchronization rule

When the basin geometry changes materially, update the relevant orientation surfaces:

- `basin-fingerprint.json`
- local `index.md`
- any equivalent basin map

If updates are intentionally deferred, record why.

### 6. Tension discovery rule

Treat tensions as discovered in use, observation, experience, contemplation, and retrospective, not as fully predictable in advance.

Use `tension-guidance.md` when a basin needs to record or classify a newly discovered tension.

### 7. Relation reconciliation rule

If an artifact changes the relation chain in a meaningful way, update the immediate backlinks it affects or record the mismatch in a visible audit artifact.

### 8. Hybrid communication rule

Use JSON when communication is structured, repetitive, routing-oriented, or machine-facing.

Use markdown when reasoning is contested, derivational, interpretive, or explanation-heavy.

JSON should not replace reasoning artifacts; it should point back to them.

Use `machine-readable-boundary.md` when the classification is unclear.

### 9. Edit lock rule

When concurrent editing risk is real, use a temporary `[filename].lock` sidecar carrying at least:

- owner
- date
- target

Remove it when editing ends.

### 10. Divergence budget rule

For one named tension, a local divergence budget should be declared explicitly.

Ground it in:

- ambiguity of the tension
- active participant or identity pressure
- reversibility of likely branches
- summary capacity of the basin

If no local grounding exists yet, use the fallback starter limit:

- at most `3` open proposals
- at most `2` unresolved counter-paths

If either limit is reached, do not keep branching the same basin.

### 11. Spark rule

When the local divergence budget is saturated, close the overloaded basin without pretending consensus exists, harvest the evidence, and start several new ideas from that evidence.

Mark such a basin `saturated`, not `accepted`.

### 12. Context-pass rule

Before the first proposal in a new basin, choose and record a startup context-pass mode.

Use:

- `lightweight` mode for tightly scoped basins
- `full` mode when startup complexity or downstream protocol risk is high

The chosen mode should be grounded rather than intuitive alone.

Use `protocol-context-pass.md` for the gating criteria and minimal recording requirement.

### 13. Communication-first rule

Treat protocol moves first as communicative perturbations in a shared field:

- proposals invite participation
- implementations make a move concrete
- validations report how the field responded
- interpretations say what the completed movement means

The protocol should help these loops stay coherent.

It should not be reduced to command flow or mere checklist execution.

### 14. Authorship separation rule

Unless a basin explicitly declares a weaker single-identity mode, the default loop should be multi-identity or multi-participant across the main cycle.

In normal use:

- the same real participant should not carry proposal, implementation, and validation alone for the same concern
- validation should come from a different real participant or at least a different declared identity than the implementation it evaluates
- no participant should author artifacts in the name of another real participant or another agent's reserved identity

Single-identity loops are still allowed when needed for exploration, startup, or constrained testing, but they should be treated as weaker evidence and marked accordingly in the basin.

## Minimal invariants

- `returnability`: another participant can reconstruct why the current state exists
- `geometry`: meaningful artifacts expose how they connect to the wider field
- `validation`: acceptance claims require positive validation
- `interpretation`: resolved chains do not stop at validation alone
- `bounded branching`: unresolved loops stay finite
- `summary fidelity`: orientation surfaces do not drift too far from the live chain
- `provenance separation`: validation evidence is stronger when authorship is not collapsed into one participant

## Minimal trace

Every meaningful artifact should leave at least:

```md
## Activity trace

- actor:
- date:
- purpose:
- artifact aspect: proposal | implementation | validation | interpretation | mixed
- local basin:
- entry surface used:
- edit lock used:
- source artifact(s):
- context chain followed:
- named tension basin:
- open proposal count in basin:
- open counter-path count in basin:
- pressure status:
- decision rule:
- boundary / invariant considered:
- geometry links touched:
- response links added:
- result:
- remaining uncertainty:
```

## Default entry order

1. enter through the basin fingerprint or equivalent orientation surface
2. read the local bootstrap or protocol note
3. enter the densest relevant local index
4. follow the chain for the concern
5. if the concern is resolved or the basin is stopping, read the interpretation artifact too

## Immediate use

Use this bootstrap together with `agent-protocol-instructions-v3.md`.

If a new experiment or protocol basin wants evidence for why interpretation is explicit here, inspect `../../experiments/2026-03-10-ProtocolAutonomousProbe/`.

If a participant needs the reasoning path behind these rules, start at `README.md`, `protocol-fingerprint.json`, and `entry-paths.md`, then continue into `v3-derivation.md`, `v3-evidence-map.md`, `rule-registry.json`, and the relevant guidance surfaces before applying this bootstrap.
