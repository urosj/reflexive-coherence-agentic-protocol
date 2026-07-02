# Interpretation: V5 Minimal Protocol Pocket Seven Role Synthesis

**Agent:** consensus-steward
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Seven-role synthesis of the minimal v5 protocol pocket proposal
**Depends on:** `proposal-v5-minimal-protocol-pocket-codex.md`, `validation-v5-minimal-protocol-pocket-basin-engineer.md`, `validation-v5-minimal-protocol-pocket-conversation-ux.md`, `validation-v5-minimal-protocol-pocket-invariant-math.md`, `validation-v5-minimal-protocol-pocket-field-sociologist.md`, `validation-v5-minimal-protocol-pocket-operating-viability.md`, `validation-v5-minimal-protocol-pocket-learning-facilitator.md`, `validation-v5-minimal-protocol-pocket-minimum-agent-runner.md`

## Purpose

Consolidate the seven role validations of the first direct minimal `v5`
protocol pocket proposal and decide what is accepted, what requires repair,
and what the next bounded move should be.

## Interpretation

### 1. What Changed

The parent basin now has a direct proposal that answers the original `v5`
protocol-shape questions:

1. what `v5` is;
2. how Arc and RCD combine;
3. what `v5` adds beyond `v3`/`v4`;
4. what its minimum artifact set would be;
5. when it routes to quick guidance, Arc, RCD, `v3`, or `v4`;
6. what the first usable protocol draft could be.

That proposal was validated through seven established role lenses:

- basin-engineer: mixed-positive
- conversation-ux: mixed-positive
- invariant-math: mixed-positive
- field-sociologist: mixed-positive
- operating-viability: mixed-positive
- learning-facilitator: mixed-positive
- minimum-agent-runner: mixed-positive

No role rejected the direction outright. No role accepted it as final protocol
guidance.

### 2. What This Means

The proposal answers the original `v5` questions well enough to become the
next prototype target.

Bounded accepted answers:

- `v5` is best framed as a lightweight placement and cultivation pocket.
- Arc and RCD combine as two axes of attention in one field, not as phases in a
  pipeline.
- `v5` adds pre-execution placement, routing, conversational scaffolding, and
  minimal returnable state; it does not replace `v3` or `v4`.
- The first repository shape should be small: entry README, runner guide,
  routing rules, record floor, and minimal example.
- The first usable draft should be a five-move conversational loop:
  start light, ask one placement-revealing question, choose route, record the
  smallest returnable state, and obey `next_allowed_action`.

The consensus claim ceiling is:

```text
Accept as a bounded mixed-positive prototype target for v5 pocket design.
Do not accept as final v5 protocol text, selector guidance, schema, UI,
template set, or protocols/v5 creation.
```

### 2.1 Required Repair Bundle

The seven validations converge on a small repair bundle before a prototype
draft can be treated as accepted:

1. Separate attention from execution.
   - Replace or clarify `placement` so it does not mix Arc/RCD attention axes
     with `v3`/`v4` execution routes.
   - Candidate repair: `foreground_axis` plus `execution_route`, or a justified
     single field with strict semantics.

2. Import the executable runner constraints.
   - Inline or normatively reference the accepted `next_allowed_action` enum:
     `ask_one`, `continue_light`, `preserve_only`, `handoff_only`, `escalate`,
     `closed`.
   - Add the rule: read `next_allowed_action` before asking or adding content.

3. Restore transition and precedence rules.
   - Carry the invariant:
     `entry -> pressure_check -> active_mode -> record/park/handoff/escalate/closed`.
   - Name precedence for refusal, hidden context, contested claims, pressure,
     Arc foregrounding, RCD foregrounding, quick guidance, and `v4`
     continuation.

4. Make pressure and social fields first-class when triggered.
   - Add early pressure check.
   - Preserve authority, participant, steward, dissenter, affected-party, and
     deadline/timebox context when relevant.
   - State that silence, compliance, fast agreement, shortcutting, and nonuse
     are not consent and not user failure.

5. Carry refusal, redirect, and hidden-context prohibitions forward.
   - Do not re-elicit refused content.
   - Preserve redirect as field evidence, not agreement.
   - Preserve or escalate hidden context; do not reconstruct it.

6. Keep taxonomy runner-side and revisable.
   - Arc/RCD/`v3`/`v4` labels should be hidden unless useful.
   - Human override must be explicit: route labels are tentative and revisable.
   - Preserve human content separately from agent scaffold.

7. Add minimal examples.
   - quick pulse
   - Arc foreground
   - RCD foreground
   - redirect/refusal
   - pressure escalation
   - one complete minimal session with record and continuation behavior

### 3. What This Does Not Prove

This synthesis does not prove:

- `v5` should be promoted;
- `protocols/v5/` should be created now;
- the proposed repository artifact set is final;
- the minimal record is a final schema;
- live human usability;
- social-pressure safety in real groups;
- weak-agent independence across all enum values;
- multi-cycle RCD returnability;
- selector integration.

The result is still parent scoping, not protocol promotion.

### 4. Next Likely Move

Open a narrow prototype design refinement for the repaired minimal pocket
shape, rather than continuing enum hardening as the main line.

Suggested next refinement:

```text
refinements/2026-07-03-V5MinimalProtocolPocketPrototype
```

The first artifact in that refinement should repair the proposal around:

- `foreground_axis` versus `execution_route`;
- enum and transition invariants;
- early pressure and social-role handling;
- refusal/redirect/hidden-context prohibitions;
- taxonomy as runner-side and human-revisable;
- a complete minimal example.

Next move ceiling:

```text
prototype design refinement only; no protocols/v5 folder, no selector change,
no final guide/schema/UI/template claim.
```
