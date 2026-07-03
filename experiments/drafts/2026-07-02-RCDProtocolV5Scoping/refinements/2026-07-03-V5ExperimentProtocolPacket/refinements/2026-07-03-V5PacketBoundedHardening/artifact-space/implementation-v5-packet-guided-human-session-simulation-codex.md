# Implementation: V5 Packet Guided Human Session Simulation

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Simulated guided human-content session using the experiment packet
**Depends on:** `../../../artifact-space/proposal-v5-experiment-protocol-packet-codex.md`, `implementation-v5-packet-one-page-runner-card-codex.md`

## Purpose

Run a simulated guided human-content session to test whether the packet can
build content conversationally without becoming a template or full basin.

## IMPLEMENTATION

This is simulated evidence only. It is not a live user study and does not
promote `v5`.

### Scenario

The human wants help turning rough content into a compact basis for a future
protocol discussion. The human also mentions sponsor pressure for a fast demo.

### Simulated Transcript

Runner:

```text
What should we keep in view, and what needs to move next?
```

Human:

```text
We need v5 to help people start lighter. v3 and v4 are useful, but they are
heavy enough that agents skip them. I want a basis for explaining v5 as a
placement layer that can decide whether to use Arc, RCD, v3, v4, or quick
guidance. There is also sponsor pressure to show something quickly.
```

Runner:

```text
I see two live axes: what v5 is becoming, and what conditions would make it
usable instead of skipped. Because sponsor pressure is active, I will keep the
claim bounded. One question: what must this basis protect from being lost if
we keep it lightweight?
```

Human:

```text
It must not become just a shortcut. It has to preserve stopping, redirect,
pressure, handoff, and escalation, while still being easy to enter.
```

Runner:

```text
Then the smallest adequate basis is: v5 is an experiment-local placement and
cultivation packet. It starts light, checks pressure and boundaries, chooses
the smallest route, and records enough state to continue, stop, hand off, or
escalate. It does not replace v3 or v4. It decides when those heavier surfaces
are needed.
```

### Returnable Record

```yaml
mode: guided_human_content_basis
claim_ceiling: simulated basis record only
state_summary: Human wants a lightweight v5 basis that explains v5 as a
  placement layer for Arc, RCD, v3, v4, or quick guidance while preserving
  stop, redirect, pressure, handoff, and escalation.
pressure_signal: sponsor pressure for quick demo
authority_or_sponsor: sponsor pressure mentioned by human
foreground_axis: usability_conditions_and_protocol_identity
execution_route: v5_two_axis_calibration
route_reason: both v5 identity and sustaining usability conditions are live
next_allowed_action: continue_light
```

### Observed Packet Behavior

- The runner opened conversationally.
- The runner did not ask the human to fill a template.
- The runner noticed pressure before expanding the task.
- The runner asked exactly one placement-revealing question.
- The final basis preserved Arc/RCD/v3/v4 placement without replacing them.
- The returnable record preserved enough state for a later runner.

## Validation state

- positive validation links:
  - `validation-v5-packet-guided-human-session-simulation-role-subset-codex.md`
- contradictory validation links:
- current acceptance state: accepted as simulated guided-session hardening by
  subset-role validation
