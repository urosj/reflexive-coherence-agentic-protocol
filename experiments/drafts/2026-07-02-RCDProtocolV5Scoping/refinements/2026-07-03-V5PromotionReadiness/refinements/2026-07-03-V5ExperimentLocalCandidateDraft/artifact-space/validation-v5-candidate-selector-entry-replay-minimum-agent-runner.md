# Validation: V5 Candidate Selector Entry Replay

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Replay of selector entry into the experiment-local candidate `v5`
surfaces.
**Depends on:** `implementation-v5-experiment-local-candidate-draft-codex.md`

## Purpose

Test whether a low-context runner can start from candidate selector wording,
reach `runner-card.md`, and identify the first action.

## VALIDATION

### Replay Setup

Starting surface:

```text
candidate-protocol-v5/README.md
```

Selector wording tested:

```text
Use v5 when the next task is not yet execution, but placement: start light,
notice pressure, decide whether the work is quick guidance, Arc framing, RCD
placement, two-axis calibration, v4 continuation, v3 basin work, handoff,
parking, escalation, or closure.
```

### Replay Trace

1. Runner reads selector wording.
2. Runner enters `README.md`.
3. README entry order sends runner to `runner-card.md`.
4. Runner identifies first action:

   ```text
   Start light, check pressure, choose the smallest adequate route, and ask at
   most one placement question only if permitted.
   ```

5. Runner does not read every file before action.

### Returnable Record

```yaml
mode: selector_entry_replay
claim_ceiling: selector-entry replay evidence, not approved selector text
state_summary: candidate selector wording leads to README and then runner-card first action
foreground_axis: quick_contact
execution_route: v5_quick_guidance
route_reason: entry is placement, not execution
next_allowed_action: continue_light
```

### Checks

- starting surface captured: yes
- first move visible within one screen/page: yes
- runner card reached before taxonomy study: yes
- route/action values valid: yes
- four-field floor present: yes
- evidence type: low-context agent replay

### Result

- returnability result: positive
- validation polarity: positive
- verdict:
  - selector-entry replay passes for experiment-local evidence
  - selector wording remains replay-only and is not approved public selector
    text
