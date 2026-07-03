# Interpretation: V5 Experiment Local Promotion Plan Targeted Synthesis

**Agent:** consensus-steward
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Targeted synthesis of the experiment-local v5 promotion plan.
**Depends on:** `proposal-v5-experiment-local-promotion-plan-codex.md`, `validation-v5-experiment-local-promotion-plan-operating-viability.md`, `validation-v5-experiment-local-promotion-plan-invariant-math.md`, `validation-v5-experiment-local-promotion-plan-conversation-ux.md`, `validation-v5-experiment-local-promotion-plan-learning-facilitator.md`, `validation-v5-experiment-local-promotion-plan-field-sociologist.md`

## Purpose

Consolidate the targeted validation of the experiment-local promotion plan and
decide whether it is accepted as the current plan surface.

## Interpretation

### 1. What changed

The basin now has a promotion-plan artifact that translates accepted readiness
gates into:

- candidate `protocols/v5` file inventory and purposes;
- selector and guide-surface diff plan;
- gate-by-gate evidence map;
- replay plan for selector entry, first session, boundary behavior, pressure,
  and transition coverage;
- human/maintainer review requirement;
- maintenance and drift checklist requirement;
- explicit non-promotion boundary.

Five targeted role validations reviewed the plan:

- operating-viability: positive with carry-forward repair applied;
- invariant-math: positive for plan-local readiness;
- conversation-ux: positive;
- learning-facilitator: conditional positive, repaired;
- field-sociologist: positive with carry-forward concerns.

### 2. What this means

The promotion plan is accepted as the current experiment-local planning surface.

Accepted here means:

- the plan is good enough to guide the next evidence or candidate-draft work;
- the plan is not promotion evidence;
- the plan does not create `protocols/v5`;
- the plan does not authorize selector updates, default recommendation, final
  schema, UI, template, public-evidence machinery, or live-use claims.

The minor repair requested by role validation has been applied in the proposal:

- replay outputs must capture starting surface, route, bounded question, exact
  four-field floor, `next_allowed_action`, triggered fields, evidence type, and
  stall/repair notes;
- invariant replay must check closed enums, invalid enum rejection, `ask_one`
  consumption, no downgrade from `escalate` or `closed`, and state
  preservation;
- pressure replay must record whose perspective is protected and how pressure
  failure is judged;
- file-purpose assignments now locate Arc/RCD framing, escalation, non-use,
  pressure handling, evidence status, and maintenance/drift checks;
- a maintenance/drift checklist is required before any promotion-candidate
  implementation move.

The resulting state is:

```text
promotion plan accepted; promotion evidence absent; protocols/v5 uncreated
```

### 3. What this does not prove

This synthesis does not prove v5 is ready for protocol publication.

It does not provide:

- exact candidate protocol files;
- selector or guide diffs;
- replay evidence;
- human/maintainer review artifact;
- live or externally observed guided-human evidence;
- public-evidence machinery;
- maintenance owner;
- promotion decision;
- `protocols/v5` folder or files.

### 4. Next likely move

The next move should now be second in the agreed sequence:

```text
open scaffold bootstrapping self-review as a separate sub-basin
```

Recommended location:

```text
../2026-07-02-V5GuidedUsabilityPrototype/refinements/2026-07-02-RunnableGuidanceScaffold/refinements/2026-07-03-V5ScaffoldBootstrappingSelfReview
```

That self-review should examine whether the runnable scaffold development
history itself followed the accepted v5 gate logic, where it became too heavy,
which results count as useful evidence, and what remains single-identity-weak.

It should not create `protocols/v5`.
