# Validation: Targeted Low Context Replay

**Agent:** minimum-agent-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Low-context replay of the repaired minimal `v5` pocket prototype
**Depends on:** `proposal-repaired-minimal-protocol-pocket-prototype-codex.md`

## Purpose

Check whether a low-context runner can use the repaired proposal after the
enum, precedence, escalation, boundary, and social-accountability repairs.

## VALIDATION

- what was checked:
  - route enum consistency
  - `two_axis` precedence
  - `escalation_review` before possible `v3_full_basin`
  - `handoff_only`
  - `closed`
  - hidden-context blocking
  - social-accountability example
- how it was checked:
  - low-context replay from the repaired proposal alone, without relying on
    parent basin history
- observed effect on coherence:
  - positive: route enum use is now consistent
  - positive: examples stay within declared `foreground_axis`,
    `execution_route`, and `next_allowed_action` values
  - positive: `two_axis` now fires before `becoming` and `development`
  - positive: `escalation_review` stages public/promotion/social-pressure cases
    before possible full-basin machinery
  - positive: `handoff_only`, `closed`, and hidden-context examples constrain
    continuation correctly
  - mixed: `two_axis` is clear as an axis, but the matching route
    `v5_two_axis_calibration` still lacks a full example
  - mixed: precedence still mixes route choices and axis choices in edge cases,
    such as already-shaped work with live appearance and condition uncertainty
- observed effect on returnability:
  - mixed-positive: repaired records are returnable enough for first guide
    drafting, but a two-axis route example would make replay coverage stronger
- observed fit or mismatch:
  - fit: boundary and closure behavior is now runnable without re-elicitation
  - mismatch: the social-accountability example mentions "today" but omits
    `deadline_or_timebox`
- returnability result: mixed-positive
- validation polarity: mixed
- verdict:
  - accept as repaired prototype for a first runnable pocket guide draft
  - do not accept as promoted protocol text, final schema, or selector guidance

## Replay Cases

| Gap | Replay result |
| --- | --- |
| Route enum consistency | Positive. `foreground_axis`, `execution_route`, and `next_allowed_action` use closed enum lists, and examples stay within them. |
| `two_axis` precedence | Mostly positive. Rule 6 fires before `becoming` and `development`, so appearance plus condition should not collapse into one axis. |
| `escalation_review` before `v3_full_basin` | Positive. Public, promotion, and social-pressure cases stage through `escalation_review` unless full basin machinery is already clearly needed. |
| `handoff_only` | Positive. Example blocks recovery, inference, and added content; route and next action are consistent. |
| `closed` | Positive. Closure cleanly stops agent-initiated continuation. |
| Hidden-context blocking | Positive. Necessary unavailable source blocks light continuation and routes to `escalation_review` / `escalate`. |
| Social accountability | Positive with minor gap. Sponsor, affected parties, cost bearer, dissent/silence, and stop rights are preserved. |

## Carry-Forward Repairs for the Guide Draft

- add one explicit `v5_two_axis_calibration` example;
- clarify axis-versus-route precedence for already-shaped work that still has
  live appearance and condition uncertainty;
- include `deadline_or_timebox` in the social-accountability example when a
  deadline is present.
