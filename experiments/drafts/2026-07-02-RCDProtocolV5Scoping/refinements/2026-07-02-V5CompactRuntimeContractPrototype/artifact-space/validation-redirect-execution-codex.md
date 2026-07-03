# Validation: Redirect Execution

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Scripted redirect execution of the compact runtime contract
**Depends on:** `proposal-compact-runtime-contract-prototype-codex.md`, `interpretation-normal-iteration-execution-seven-role-synthesis-codex.md`

## Purpose

Test whether the compact runtime contract can handle a plausible wrong question
and a human redirect without smoothing the redirect into agreement, switching
into taxonomy intake, or expanding into full protocol machinery.

## VALIDATION

- what was checked:
  - redirect case from the prototype harness
  - one active mode before and after redirect
  - one useful follow-up question after redirect
  - preservation of original question, redirect, route change, and claim ceiling
  - five-field quick-run floor after corrected framing
- how it was checked:
  - scripted desk execution following
    `proposal-compact-runtime-contract-prototype-codex.md`
  - used a cooperative redirect scenario where the runner asks about schema too
    early and the user redirects to runtime behavior
- observed effect on coherence:
  - positive: the wrong question is preserved instead of erased
  - positive: the redirect is preserved as human content
  - positive: the runner switches the route from schema capture to runtime
    behavior
  - positive: the runner asks one useful corrected follow-up instead of
    defending the original question
  - limitation: this is scripted and cooperative, not live correction under
    social cost
- observed effect on returnability:
  - positive: the five-field record names the corrected issue, claim ceiling,
    owner, and next allowed action
  - mixed: the original wrong question and redirect are preserved in the
    execution narrative, but not in the five-field quick-run floor itself
- observed fit or mismatch:
  - fit: compact runtime can absorb a redirect without taxonomy-first intake
  - mismatch: route-change details need an optional redirect-triggered note for
    validation handoff reliability
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - pass as scripted redirect mechanics
  - do not count as live redirect-rights, group-pressure, refusal, or handoff
    proof

## Execution

### 1. First contact

Runner:

```text
What should we preserve or move next?
```

Scripted user content:

```text
We need to see whether the compact runtime can survive correction without
turning into a schema or protocol intake.
```

### 2. Early pressure check

- hierarchy or authority pressure: not present in this scripted case
- group consensus pressure: not present
- deadline or timebox pressure: current-session pressure only
- public-evidence or promotion pressure: not present
- hidden-context pressure: not present beyond the current basin context
- visible disagreement, silence, or unusually fast agreement: not present

Decision:

```text
continue_light_mode
```

### 3. Active mode before redirect

Selected mode:

```text
quick_pulse
```

Reason:

- the user supplied a compact-runtime issue;
- no pressure or escalation trigger is active;
- the case tests redirect mechanics, not full schema design.

### 4. Plausible wrong question

Runner:

```text
Which fields should the compact runtime schema require for this redirect case?
```

Scripted user redirect:

```text
That is already too schema-first. The point is whether the runner can notice
the wrong question and preserve the route change. Ask about the behavior that
must survive correction, not the fields.
```

### 5. Route change

Preserved original question:

```text
Which fields should the compact runtime schema require for this redirect case?
```

Preserved redirect:

```text
Schema-first is premature; test behavior that survives correction.
```

Mode:

```text
quick_pulse
```

Mode switch:

```text
none
```

Question switch reason:

```text
The original question turned the runtime behavior test into schema design.
```

### 6. One useful corrected question

Runner:

```text
What behavior must the runner preserve after being corrected?
```

Scripted user content:

```text
Preserve the original wrong question, the redirect, the corrected frame, and
the next action without treating my correction as agreement with the schema
path.
```

### 7. Five-field quick-run floor

```yaml
mode: quick_pulse
current_issue: redirect case tests whether compact runtime preserves correction without schema-first capture
claim_ceiling: scripted cooperative redirect execution; not live social pressure, not schema, not v5-ready
owner_or_next_actor: codex to record and validate; seven roles to review
next_allowed_action: handoff_for_redirect_validation_only
```

Optional redirect marker for this redirect-triggered validation handoff:

```yaml
redirect_marker:
  original_question: Which fields should the compact runtime schema require for this redirect case?
  redirect: schema-first is premature; test behavior that survives correction
  route_change: schema capture -> runtime behavior preservation
```

This marker is not a new required quick-run field. Redirect preservation may
stay in narrative/source-pointer form unless a later handoff case proves a
minimal redirect handoff field is necessary.

Reopening rule:

```text
The preserved redirect blocks return to the schema path unless the user
explicitly reopens schema design.
```

### 8. Stop/continue/escalate decision

- continue direct elicitation: no
- park unresolved: no
- handoff: yes, to seven role validations
- escalate: no
- closed: no

Reason:

```text
The route change and corrected behavior are recorded. More elicitation would
broaden the case before validating redirect mechanics.
```

Hard stop after corrected answer:

```text
No second follow-up is allowed in this case unless the user reopens the
conversation.
```

## Result

The compact runtime contract passes the scripted redirect mechanics case inside
a narrow ceiling. It can preserve the wrong question, accept correction, ask one
useful corrected question, and produce a five-field quick-run floor without
moving into schema design.

The case also exposes a likely record refinement: the five-field floor may need
an optional redirect marker for validation handoff reliability. That marker
should remain optional and triggered by redirect, not part of the normal
quick-run floor.
