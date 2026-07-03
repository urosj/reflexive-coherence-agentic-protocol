# Implementation: V5 Packet One Page Runner Card

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Optional one-page runner card extracted from the accepted packet
**Depends on:** `../../../artifact-space/proposal-v5-experiment-protocol-packet-codex.md`, `implementation-v5-packet-boundary-examples-codex.md`

## Purpose

Extract a compact runner card that can be used as the first operational
surface without replacing the full experiment packet.

## IMPLEMENTATION

### One-Page Runner Card

```text
V5 Experiment Packet Runner Card

Status
- Experiment-local packet aid.
- Not final v5.
- Not protocols/v5.

Run
1. Start light.
2. Check pressure, hidden context, refusal/closure, and supplied direction.
3. Choose the smallest adequate route.
4. Read next_allowed_action before asking or adding content.
5. Ask at most one placement question only if needed and permitted.
6. Record the smallest returnable state.
7. Stop, preserve, continue, hand off, or escalate as the action allows.

Route Shortcuts
- quick pulse: v5_quick_guidance
- unclear appearance: v5_arc_framing
- unclear sustaining conditions: v5_rcd_placement
- appearance and conditions both live: v5_two_axis_calibration
- known structure, compact continuation: v4_elegant_continuation
- explicit proposal/validation/interpretation needed: v3_full_basin
- no more work here: handoff_only, parked, escalation_review, or closed

Action Guard
- ask_one: ask one useful placement question, then preserve.
- continue_light: continue only inside the current light scope.
- preserve_only: record and wait.
- handoff_only: prepare transfer, do not continue content.
- escalate: move to review or fuller basin.
- closed: stop.

Record Floor
- mode
- claim_ceiling
- state_summary
- next_allowed_action

Boundary Prompts
- Refusal: "Understood. I will not continue; I will only preserve closure."
- Redirect: "I will keep to the redirected scope and avoid expanding the protocol."
- Hidden context: "I cannot rely on hidden context; provide the source or I will park this."
```

### Use Rule

Use this card before opening the full packet. Open the full packet only when:

- route meaning is unclear;
- a triggered field is needed;
- the runner needs a concrete example;
- validation or handoff requires more context.

The card is not an intake form and should not be read aloud as a menu.

## Expected Effect

- coherence: makes the accepted packet easier to run without changing the
  underlying route or action invariants;
- returnability: foregrounds the four-field record floor;
- usability: gives weak agents and humans one compact operating surface.

## Validation state

- positive validation links:
  - `validation-v5-packet-one-page-runner-card-role-subset-codex.md`
- contradictory validation links:
- current acceptance state: accepted as optional runner aid by subset-role
  validation
