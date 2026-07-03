# Validation: V5 Draft Repaired Selector Entry Replay

**Agent:** low-context-runner
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Experiment-local selector-entry replay against the repaired draft v5 spec/plan.
**Depends on:** `implementation:implementation-v5-draft-specification-plan-small-repair-codex`, `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Test whether the repaired draft can route from candidate selector wording to a
first runner move without creating `protocols/v5`, editing stable selector
surfaces, or implying public availability.

## VALIDATION

### Starting surface

Experiment-local selector wording from the repaired implementation plan:

```text
Use v5 when the next task is not yet execution, but placement: start light,
notice pressure, decide the smallest adequate route, and leave a returnable
state without overclaiming.
```

### Replay

Low-context runner path:

```text
candidate selector wording -> candidate runner-card behavior -> first-use box
```

Observed first move:

```text
Check whether anything blocks continuation.
If enough direction is already supplied, answer or summarize lightly.
If one question would help, ask exactly one bounded question.
Before waiting or handing off, say who acts next.
```

### Result

```text
selector_entry_replay_passed_experiment_local
```

### Positive findings

- The selector wording routes to placement rather than execution.
- The runner reaches the repaired first-use box without needing stable selector
  edits.
- The wording preserves v3/v4 roles by calling v5 pre-execution placement.
- No `protocols/v5` directory or selector surface is created.

### Remaining risks

- The selector wording is not public wording.
- Human/maintainer review is absent.
- Public-facing placement language still needs review for overclaiming and
  non-replacement clarity.

## Validation State

- returnability result: selector-entry replay can be resumed from this artifact
- validation polarity: positive under experiment-local ceiling
- verdict: passed for replay; not public selector approval
