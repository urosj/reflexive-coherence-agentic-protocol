# Implementation: V5 Placement Routing Execution Map

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Root-basin execution map for v5 as placement, routing, and scaffolding layer
**Depends on:** `interpretation-rcd-v5-scoping-decision-codex.md`, `interpretation-v5-guided-usability-aspect-codex.md`, `../refinements/2026-07-02-V5GuidedUsabilityPrototype/refinements/2026-07-02-RunnableGuidanceScaffold/artifact-space/interpretation-runnable-guided-usability-scaffold-consensus-codex.md`

## Purpose

Record the root-basin execution map that connects Arc of Becoming, Reflexive
Coherence Development, v5 placement/routing, and v3/v4 execution. This artifact
does not implement `v5`; it implements the current architectural clarification
so later refinements do not treat `v5` as a replacement for `v3` or `v4`.

## IMPLEMENTATION

### 1. Implemented framing

The root scoping basin now treats the candidate `v5` direction as a placement
and routing layer:

```text
Arc of Becoming -> frames the unknown and interprets becoming
RCD -> places direction, condition, and iteration sequence
v5 candidate -> routes and scaffolds entry into the right kind of work
v3/v4 -> execute heavier coherence maintenance when triggered
```

This means:

- `v5` does not supersede `v3` or `v4`;
- `v5` helps decide what kind of move is happening;
- `v3` and `v4` remain the heavier execution surfaces for coherence
  maintenance, audit, and basin pressure;
- Arc and RCD supply framing and developmental placement that v3/v4 were not
  designed to carry alone.

### 2. Execution sequence

Use this sequence when a human or agent enters a possible `v5`-shaped session:

1. Start lightweight.
   - Use a conversational quick pulse unless a full basin/audit trigger is
     already visible.
   - Ask what must be preserved, decided, understood, or moved next.

2. Identify the pressure.
   - Unknown-oriented pressure: the situation needs framing, ladders, or
     interpretation of what is emerging.
   - Directional pressure: the situation needs placement in a larger
     developmental sequence.
   - Coherence-maintenance pressure: claims, boundaries, evidence, roles, or
     artifacts are under enough pressure to need explicit protocol machinery.
   - Usability pressure: the work may be skipped if the entry surface is too
     heavy.

3. Place the move.
   - If the main pressure is unknown/framing/interpretation, use Arc of
     Becoming as the frame.
   - If the main pressure is direction, condition, stewardship, or sequence,
     use RCD as the placement frame.
   - If the main pressure is entry, capture, handoff, or mode selection, use
     the `v5` placement/routing scaffold.
   - If the main pressure is contested coherence, validation, promotion, or
     basin integrity, escalate into `v3` or `v4` execution.

4. Select the guided mode.
   - `quick_pulse`: shortest path to a returnable record.
   - `guided_human_content`: conversational elicitation before templates.
   - `template_assisted_comparator`: compare template capture against
     conversation.
   - `agentic_basin_creation`: agent proposes scaffold when basin-worthy
     structure appears.
   - `full_audit_promotion`: explicit escalation into heavier coherence
     maintenance.

5. Capture a minimal record.
   - Record human content separately from agent scaffold.
   - Preserve redirects, refusals, and wrong-question moments.
   - Name claim ceiling, uncertainty, next move, and escalation state.

6. Check re-entry.
   - A later human or agent should be able to resume from the record without
     needing the full transcript.
   - If re-entry would fail, stop or escalate.

7. Continue, stop, or escalate.
   - Continue only while the mode still fits the pressure.
   - Stop with a parked record when the light path has done enough or time runs
     out.
   - Escalate into `v3`/`v4` execution when coherence maintenance is no longer
     safely lightweight.

### 3. Connection table

| Surface | Primary function | Connection to v5 candidate |
| --- | --- | --- |
| Arc of Becoming | Frames the unknown, ladders, and becoming-interpretation | Supplies framing when the entry question is "what kind of becoming is this?" |
| RCD | Places condition, direction, stewardship, and iteration sequence | Supplies placement when the entry question is "where is this move in development?" |
| v5 candidate | Routes, scaffolds, and keeps entry light | Selects mode, preserves minimal record, and decides whether to stop or escalate |
| v3 | Executes explicit coherence maintenance under pressure | Receives escalations that require full basin/audit discipline |
| v4-elegant | Executes compact continuation when coherence structure is known | Receives lightweight continuation work after placement is clear |
| Guided usability prototype | Tests whether the placement layer can be used without becoming too heavy | Child refinement for usability and mode-selection proof |
| Runnable guidance scaffold | Executes the first validation harness for quick pulse, redirects, refusal, re-entry, and escalation | Child-child refinement; still active and not replaced by this root implementation |

### 4. Cross-reference to the active continuation

The runnable scaffold continuation remains the active execution test surface:

- `../refinements/2026-07-02-V5GuidedUsabilityPrototype/refinements/2026-07-02-RunnableGuidanceScaffold/artifact-space/interpretation-runnable-guided-usability-scaffold-consensus-codex.md`

This implementation changes what that continuation is testing. It is not
testing whether `v5` replaces `v3`/`v4`. It is testing whether the placement
and routing layer can be entered conversationally, recorded minimally, and
escalated correctly.

### 5. Root-basin effect

The root basin now has an executable architecture for future scoping:

```text
light entry -> pressure identification -> placement -> guided mode -> minimal record -> re-entry -> stop/continue/escalate
```

This should guide later proposals and validations:

- proposals should state which layer they affect;
- validations should check whether routing keeps the layers distinct;
- child refinements should say whether they test placement, usability,
  execution, or promotion;
- no artifact should imply that `v5` promotion is automatic because this map
  exists.

## Validation state

- positive validation links:
  - `interpretation-rcd-v5-scoping-decision-codex.md`
  - `interpretation-v5-guided-usability-aspect-codex.md`
  - `../refinements/2026-07-02-V5GuidedUsabilityPrototype/refinements/2026-07-02-RunnableGuidanceScaffold/artifact-space/interpretation-runnable-guided-usability-scaffold-consensus-codex.md`
- contradictory validation links: none
- current acceptance state: implemented as root execution map; not yet
  independently validated as a final v5 architecture
