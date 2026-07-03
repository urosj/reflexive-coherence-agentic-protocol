# Validation: V5 Draft Specification Plan

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Minimum-agent-runner validation of the draft v5 specification and implementation plan.
**Depends on:** `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Check whether a low-context agent can run from the draft specification and
implementation plan without turning v5 into a heavy intake process or premature
promotion move.

## VALIDATION

### What was checked

- whether v5 remains placement-first;
- whether closed route/action enums are usable by a low-context runner;
- whether the four-field record floor prevents schema creep;
- whether stop, redirect, hidden-context, pressure, handoff, and closure
  boundaries are visible early.

### How it was checked

Role-lens review of the draft specification and implementation-plan proposals.

### Result

```text
accepted_after_small_repair
```

### Strongest positives

- The draft keeps v5 light: placement first, execution only when routed.
- Closed route/action enums plus precedence give a low-context agent enough
  structure to act without inventing protocol.
- The four-field record floor is a good anti-heaviness constraint.
- Stop, redirect, hidden-context, pressure, high-stakes, handoff, and closure
  boundaries are explicit and early.
- The implementation plan prevents promotion-by-momentum and avoids adding
  templates or extra files.

### Repair requirements

- Clarify whether the selected route must be recorded. The spec says exactly
  one route is active, but route fields are optional.
- Clarify that the default opening counts as the one allowed question.
- Align validation outcome names across the plan and basin next move.
- Put action-owner labeling directly into first-use runner behavior before
  waiting or handing off.

### Replay risks

- A low-context agent may over-read triggered fields as an intake checklist.
- `v4_elegant_continuation` versus `v5_quick_guidance` may be fuzzy for
  already-shaped lightweight work.
- Pressure/escalation rules should be replay-tested for over-escalation.
- Without route-recording repair, replay artifacts may be returnable but not
  reconstructable.

## Validation State

- returnability result: repair required before replay
- validation polarity: mixed-positive
- verdict: accepted_after_small_repair
