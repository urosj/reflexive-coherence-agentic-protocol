# Interpretation: V5 Draft Specification Implementation Plan Scoping Incorporation

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Root incorporation of draft v5 specification and implementation-plan content surfaced by promotion readiness.
**Depends on:** `basin:2026-07-03-V5PromotionReadiness`

## Purpose

Record, at the main `RCDProtocolV5Scoping` level, that the direct child basin
`V5PromotionReadiness` now surfaces experiment-local draft v5 specification and
implementation-plan content. The root does not need to track the internal
sub-basin topology; it only needs the child basin's current semantic result and
next move.

## Interpretation

### 1. What changed

The `V5PromotionReadiness` child basin now surfaces two unvalidated draft
proposal contents:

- draft v5 specification content:
  - states v5 as a lightweight placement, routing, and cultivation pocket;
  - preserves Arc and RCD as attention axes;
  - keeps `v3` and `v4-elegant` as execution surfaces, not obsolete
    predecessors;
  - defines route/action enums, record floor, runtime loop, guided-session
    behavior, boundary rules, and invariants;
  - incorporates the live-session repair requirement that source conversation
    records and explicit action-owner labels matter.
- draft v5 implementation-plan content:
  - names the possible future `protocols/v5` file inventory;
  - defines selector/guide diff planning without applying it;
  - defines validation, repair, replay, promotion gates, implementation steps,
    and stop conditions;
  - explicitly keeps `protocols/v5` uncreated.

The immediate readiness basin was updated so its next move is no longer a
generic evidence-choice question. Its next move is now seven-role validation of
the draft specification and implementation-plan content.

### 2. What this means

Root scoping has crossed from evidence accumulation into specification
consolidation.

The main v5 question is no longer only:

```text
What evidence is missing before promotion?
```

It is now:

```text
Does the consolidated draft specification and implementation plan faithfully
express the accepted v5 shape without becoming too heavy or implying promotion?
```

This is a stronger and more concrete review surface than the earlier packet,
guide, or replay artifacts because it names the candidate protocol semantics
and the future implementation mechanics together while still keeping them
separate.

Root-level current state:

```text
draft_specification_composed_but_unvalidated
```

### 3. What this does not prove

This does not prove:

- the draft specification is accepted;
- the implementation plan is executable without repair;
- selector wording is ready;
- public-facing protocol wording is ready;
- human or maintainer review has occurred;
- independent observation has occurred;
- ecological/domain validation exists for the farm artifact;
- `protocols/v5` should be created.

It also does not resolve the usability-weight risk. The draft may still be too
heavy, too taxonomic, or too promotion-like once validators review it.

### 4. Next likely move

Run seven-role validation inside `V5PromotionReadiness` over the draft
specification and implementation-plan content it now surfaces.

Recommended roles:

- minimum-agent-runner;
- conversation-ux;
- invariant-math;
- field-sociologist;
- operating-viability;
- learning-facilitator;
- basin-engineer.

The validation question should be:

```text
Is this an acceptable draft specification and implementation-plan basis for
repair and replay, without creating protocols/v5?
```

Allowed outcomes:

```text
accepted_as_draft_spec_basis
accepted_after_small_repair
not_ready_for_replay
```

Forbidden outcome:

```text
ready_to_create_protocols_v5
```
