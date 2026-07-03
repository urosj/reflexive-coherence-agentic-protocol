# Validation: V5 Draft Specification Plan

**Agent:** conversation-ux
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversation-UX validation of the draft v5 specification and implementation plan.
**Depends on:** `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Check whether the draft keeps first use conversational, bounded, and clear
about who acts next.

## VALIDATION

### What was checked

- conversational first-use;
- one-question behavior;
- action-owner clarity;
- template-capture resistance;
- human-facing exposure of route/record machinery.

### How it was checked

Role-lens review of the draft specification and implementation-plan proposals.

### Result

```text
accepted_after_small_repair
```

### Strongest positives

- Guided sessions stay conversational.
- Taxonomy remains runner-side.
- The runner is told to skip intake when enough direction is already supplied.
- One-question discipline is mostly protected through `ask_one`, permission
  consumption, and post-question `preserve_only`.
- Action-owner labels are present:
  `runner_will_act`, `human_choice_needed`, `waiting_for_human_content`, and
  `session_close_or_record`.
- Template capture is resisted by the four-field floor and triggered-field
  discipline.

### Repair requirements

- Repair the default opening. `What should we keep in view, and what needs to
  move next?` is a compound two-question prompt. Make it one bounded question
  or present the two clauses as alternatives.
- Require visible ownership before every wait or handoff, not only as an
  internal label.
- Add an explicit first-use guard: humans should not see empty route/record
  YAML or triggered-field lists unless needed.

### Replay risks

- RCD mini-card and triggered-field inventory could become hidden intake.
- `human_choice_needed` and `waiting_for_human_content` may blur unless examples
  distinguish choice-selection from content-waiting.
- Low-context agents may over-explain the route enum unless the runner card
  keeps the human-facing surface plain.

## Validation State

- returnability result: repair required before replay
- validation polarity: mixed-positive
- verdict: accepted_after_small_repair
