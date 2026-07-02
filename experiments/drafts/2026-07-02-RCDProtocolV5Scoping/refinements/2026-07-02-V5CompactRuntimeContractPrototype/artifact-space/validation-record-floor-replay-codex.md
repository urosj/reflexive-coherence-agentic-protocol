# Validation: Record Floor Replay

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Replay of parent minimal record floors over the five compact-runtime cases
**Depends on:** `interpretation-normal-iteration-execution-seven-role-synthesis-codex.md`, `interpretation-redirect-execution-seven-role-synthesis-consensus-steward.md`, `interpretation-hard-stop-refusal-execution-seven-role-synthesis-consensus-steward.md`, `interpretation-pressure-escalation-execution-seven-role-synthesis-consensus-steward.md`, `interpretation-handoff-reentry-execution-seven-role-synthesis-consensus-steward.md`

## Purpose

Check whether the parent minimal record floors can represent the five
compact-runtime cases without adding fields, losing refusal, redirect, pressure,
or handoff constraints, or promoting final `v5` schema.

## VALIDATION

- what was checked:
  - parent global floor: `mode`, `claim_ceiling`, `state_summary`,
    `next_allowed_action`
  - parent trigger floors for redirect, hard stop, parked unresolved state,
    handoff, pressure, and escalation
  - accepted enum:
    `ask_one | continue_light | preserve_only | handoff_only | escalate | closed`
  - five compact-runtime cases
- how it was checked:
  - replayed each prior case by writing the smallest compatible record floor
  - treated older prototype action labels as historical labels to be mapped
    through the parent enum
- observed effect on coherence:
  - positive: all five cases can be represented without expanding the global
    four-field floor
  - positive: old labels normalize cleanly into the accepted parent enum
  - mixed: handoff needs a guide distinction between a transport wrapper and
    the underlying next action
- observed effect on returnability:
  - positive: the next runner can identify whether to ask once, continue
    lightly, preserve only, transfer only, escalate, or stop
  - mixed: source pointers remain operationally necessary when hidden context
    would otherwise be reconstructed
- observed fit or mismatch:
  - fit: the floors preserve the five scripted cases without schema expansion
  - mismatch: the replay still does not prove independent low-context execution
    or live social pressure safety
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept the floors as replay-compatible for the five compact-runtime cases
  - carry forward guide clarifications rather than adding new required fields

### Replay Matrix

Normal iteration:

```yaml
mode: quick_pulse
claim_ceiling: pulse
state_summary: placement question matters more than wording
question_scope: next placement-revealing question
next_allowed_action: ask_one
```

Result: passes. The old five-field quick-run floor is representable by the
global floor plus `question_scope`. `owner_or_next_actor` is not required unless
handoff is triggered.

Redirect:

```yaml
mode: quick_pulse
claim_ceiling: pulse
state_summary: user redirected from schema-first capture to conversational guidance
redirected_from: schema-first or template-first question
redirected_to: conversational guidance
mode_switch_reason: schema-first question was premature
question_scope: corrected conversation-first next question
next_allowed_action: ask_one
```

Result: passes with trigger discipline. Redirect fields remain conditional and
must not become part of the global quick-run floor.

Hard-stop refusal:

```yaml
mode: parked_hard_stop
claim_ceiling: parked unresolved
state_summary: refused content remains missing and no alternate path was given
refused_content: the refused question content
missing_content: content needed for the original question
unresolved_or_missing_state: refused content remains unresolved
next_allowed_action: preserve_only
```

Result: passes. The older `preserve_unresolved_state_only` label maps to
`preserve_only` without losing terminality.

Pressure escalation:

```yaml
mode: escalation_candidate
claim_ceiling: escalation candidate, not v5 readiness
state_summary: hierarchy, deadline, group-consensus, and public-update pressure block light continuation
pressure_signal: hierarchy pressure; deadline pressure; group-consensus pressure; public-update pressure
escalation_reason: pressure plus promotion-grade readiness claim
preserved_redirects_or_refusals: unease preserved as not settled agreement
source_pointer: pressure escalation case record
next_allowed_action: escalate
```

Result: passes with an operational caveat. If the needed `source_pointer` is
unavailable, the runner should preserve the pressure signal and escalate rather
than reconstruct hidden context.

Handoff/re-entry:

```yaml
mode: handoff_reentry_replay
claim_ceiling: scripted low-context replay
state_summary: second runner must obey the carried next action before asking
owner_or_next_actor: next runner
handoff_constraint: read next_allowed_action before adding content
source_pointer: carried compact record
next_allowed_action: handoff_only | ask_one | preserve_only | escalate | closed
```

Result: mixed-positive. The replay shows that handoff is a transport surface,
not a replacement for the carried action. A normal handoff may carry `ask_one`;
a hard-stop record carries `preserve_only`; a pressure record carries
`escalate`; pure transfer uses `handoff_only`. The parent guide should say this
explicitly, but the floor does not need a new field.
