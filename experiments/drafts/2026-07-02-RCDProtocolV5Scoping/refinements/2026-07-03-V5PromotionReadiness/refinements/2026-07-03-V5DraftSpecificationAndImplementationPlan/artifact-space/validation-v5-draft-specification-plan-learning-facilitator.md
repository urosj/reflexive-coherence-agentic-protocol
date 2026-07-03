# Validation: V5 Draft Specification Plan

**Agent:** learning-facilitator
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Learning-facilitator validation of the draft v5 specification and implementation plan.
**Depends on:** `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Check whether the draft teaches a first-time human or runner what v5 does, what
happens first, and what happens next.

## VALIDATION

### What was checked

- first-time runner learnability;
- ordinary-language entry;
- first action clarity;
- exposure to protocol vocabulary;
- action-owner label visibility.

### How it was checked

Learning-oriented review of first-use language, ordinary-language entry, and
the relation between guide card, record floor, and action-owner labels.

### Result

```text
accepted_after_small_repair
```

### Strongest positives

- The draft teaches the core stance: start light, place before executing, route
  narrowly, and record minimally.
- The one-question rule, four-field floor, and action-owner labels support
  first-time usability.
- Boundary handling is mature.
- The implementation plan avoids accidental promotion.

### Repair requirements

- Add or move an ordinary-language first-move box near the top: check
  boundaries, answer lightly if enough context exists, otherwise ask one
  bounded question.
- Reduce first-entry jargon exposure. `Arc`, `RCD`, `basin`,
  `v3_full_basin`, and `v4_elegant_continuation` need plain-language glosses
  wherever a new runner first sees them.
- Make the default opening less abstract or provide one concrete alternative.
- Align validation outcome vocabulary.

### Replay risks

- A low-context runner may explain the protocol instead of helping the user
  take the next action.
- The route table may be treated as intake taxonomy unless the runner card
  strongly foregrounds conversation first.
- The abstract opening question may produce vague reflection rather than
  actionable placement.
- If action-owner labels are not surfaced during replay, the user may still not
  know who acts next.

## Validation State

- returnability result: repair required before replay
- validation polarity: mixed-positive
- verdict: accepted_after_small_repair
