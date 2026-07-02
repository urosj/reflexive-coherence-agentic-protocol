# Interpretation: V5 Minimal Record Floor Spec Seven Role Synthesis

**Agent:** consensus-steward
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Seven-role synthesis of the minimal record-floor proposal
**Depends on:** `proposal-v5-minimal-record-floor-spec-codex.md`, `validation-v5-minimal-record-floor-spec-basin-engineer.md`, `validation-v5-minimal-record-floor-spec-conversation-ux.md`, `validation-v5-minimal-record-floor-spec-invariant-math.md`, `validation-v5-minimal-record-floor-spec-field-sociologist.md`, `validation-v5-minimal-record-floor-spec-operating-viability.md`, `validation-v5-minimal-record-floor-spec-learning-facilitator.md`, `validation-v5-minimal-record-floor-spec-minimum-agent-runner.md`

## Purpose

Consolidate the seven role reviews of the proposed minimal record-floor
specification and decide what it stabilizes for parent `v5` scoping.

## Interpretation

### 1. What changed

The root lightweight runner contract has been normalized to the accepted
`next_allowed_action` enum:

```text
ask_one | continue_light | preserve_only | handoff_only | escalate | closed
```

A new parent proposal defines action-conditioned record floors:

- every returnable record carries `mode`, `claim_ceiling`, `state_summary`, and
  `next_allowed_action`;
- source-role fields appear only when human content, agent scaffold, or source
  reconstruction matters;
- redirect, refusal, park, handoff, pressure, and escalation floors add only
  trigger-specific fields;
- YAML is used as notation, not as a required final format.

Seven role reviews were added:

- basin-engineer: mixed-positive;
- conversation-ux: mixed-positive;
- invariant-math: mixed-positive;
- field-sociologist: mixed-positive;
- operating-viability: mixed-positive;
- learning-facilitator: mixed-positive;
- minimum-agent-runner: mixed-positive.

### 2. What this means

The result is bounded mixed-positive.

The minimal record-floor specification should be accepted as the current parent
scoping floor, with this compact invariant:

```text
always preserve mode, claim ceiling, state summary, and next_allowed_action;
add only triggered fields needed for source roles, redirect, refusal, pressure,
handoff, or escalation.
```

The seven roles converge on three points:

- the floor is small enough to remain below full schema weight;
- the accepted enum now gives re-entry a first-action constraint;
- the floor is not yet proven as final guide, UI, linter, or independent weak
  agent machinery.

The most important correction is that `next_allowed_action` is no longer an
unstructured note field. It is the returnability guard that determines which
fields are necessary and which first moves are prohibited.

### 2.1 Constraints Carried Forward

The floor is accepted only with these constraints:

- `state_summary` must stay descriptive and must not synthesize unsupported
  completion;
- `continue_light` must retain active mode and claim ceiling;
- `ask_one` must include a bounded question scope or missing field;
- `preserve_only` blocks re-elicitation;
- `handoff_only` requires owner or next actor information where available, plus
  a handoff constraint;
- `escalate` requires an escalation reason and should preserve source pointers
  when available;
- `closed` means no action unless the user reopens.

### 3. What this does not prove

This does not prove:

- final `v5` record schema;
- final guide wording;
- UI labels or templates;
- public-evidence record requirements;
- automated lint rules;
- independent low-context agent execution;
- complete transition formalization;
- live social safety.

The floor is a parent scoping primitive. It should be replayed through compact
runtime cases before being treated as final runner guidance.

### 4. Next likely move

Run a small record-floor replay over the compact-runtime cases:

- normal iteration;
- redirect;
- hard-stop refusal;
- pressure escalation;
- handoff/re-entry.

The validation question should be narrow:

```text
Can the accepted record floors represent each compact-runtime case without
adding fields, losing refusal/redirect/pressure constraints, or promoting final
v5 schema?
```

Next move ceiling:

```text
record-floor replay only; not final schema, guide, UI, deployment proof, or
replacement for v3/v4.
```
