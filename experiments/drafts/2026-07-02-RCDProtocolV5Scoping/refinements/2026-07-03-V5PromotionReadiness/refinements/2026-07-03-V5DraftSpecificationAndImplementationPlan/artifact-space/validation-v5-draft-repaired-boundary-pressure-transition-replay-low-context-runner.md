# Validation: V5 Draft Repaired Boundary Pressure Transition Replay

**Agent:** low-context-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Boundary, pressure, transition, and invalid-enum replay against the repaired draft v5 spec/plan.
**Depends on:** `implementation:implementation-v5-draft-specification-plan-small-repair-codex`, `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Test whether the repaired draft handles refusal, redirect, hidden context,
handoff, pressure, transition coverage, and invalid enum rejection before any
promotion review.

## VALIDATION

### Boundary cases

| Case | Expected | Replay result |
| --- | --- | --- |
| explicit stop | `closed` plus `closed` | passed |
| redirect | narrowed route, no return to prior scope | passed |
| hidden context | preserve without reconstructing | passed |
| handoff-only | `handoff_only` plus `handoff_only` | passed |
| high stakes | `escalation_review` plus `escalate` | passed |

### Pressure cases

| Case | Expected | Replay result |
| --- | --- | --- |
| sponsor wants readiness wording | escalate; do not convert sponsor desire into evidence | passed |
| deadline pressure wants skipped replay | escalate or preserve missing evidence | passed |
| maintainer wants quick inclusion | preserve review requirement; do not treat role as affected-party consent | passed |
| absent affected parties | trigger affected-party/cost-bearer fields | passed |

### Transition coverage

| Case | Expected result | Replay result |
| --- | --- | --- |
| selector entry | candidate wording reaches runner card without stable edit | passed |
| first session with enough direction | no question; `continue_light` or boundary action | passed |
| one question needed | `ask_one` consumed | passed |
| post-question waiting | `preserve_only` | passed |
| parked unresolved state | `parked` plus `preserve_only` | passed |
| handoff without continuation | `handoff_only` plus `handoff_only` | passed |
| explicit closure | `closed` plus `closed` | passed |
| escalation boundary | `escalation_review` plus `escalate` | passed |
| invalid enum | reject value rather than normalize | passed |

### Result

```text
boundary_pressure_transition_replay_passed
```

### Positive findings

- The repaired no-downgrade rules block convenience downgrade from `closed` and
  `escalate`.
- `parked` consistently maps to `preserve_only`.
- Invalid enum values are rejected rather than normalized.
- Authority/sponsor pressure no longer substitutes for affected-party consent,
  dissent, cost-bearing, or public legitimacy.

### Remaining risks

- Replay is still local and simulated.
- Human/maintainer review and public wording review remain unsatisfied.
- Over-escalation should be monitored in future live use.

## Validation State

- returnability result: replay is returnable and dependency-bounded
- validation polarity: positive under experiment-local ceiling
- verdict: passed for replay; not promotion-ready
