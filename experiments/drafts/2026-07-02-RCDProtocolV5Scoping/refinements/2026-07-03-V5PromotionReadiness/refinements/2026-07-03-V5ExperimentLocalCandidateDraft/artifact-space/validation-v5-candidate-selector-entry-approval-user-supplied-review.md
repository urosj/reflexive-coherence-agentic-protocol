# Validation: V5 Candidate Selector Entry Approval

**Agent:** user-supplied-review
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Approval of the experiment-local selector replay path from candidate selector wording to runner card to one bounded first move.
**Depends on:** `validation:validation-v5-candidate-selector-entry-replay-minimum-agent-runner`, `interpretation:interpretation-v5-candidate-public-wording-review-repair-synthesis-consensus-steward`

## Purpose

Record the supplied selector-entry approval review for the candidate replay
path:

```text
candidate selector wording -> candidate runner card -> one bounded first move
```

This approval is experiment-local. It does not create `protocols/v5` and does
not approve stable selector installation.

## VALIDATION

### What was checked

The review checks whether a low-context runner can:

- match the repaired selector wording to an uncertain placement task;
- reach `runner-card.md` from the explicit README entry order;
- identify the first move without taxonomy knowledge or basin history;
- take the first bounded move without reading the whole card or knowing the
  closed route/action enums.

### Replay path result

1. Selector entry:
   - repaired selector wording is ordinary language;
   - the conditional phrase `when the next task is not yet execution, but
     placement` scopes v5 away from default protocol use;
   - low-context entry friction is recorded as none.
2. Reaching the runner card:
   - README entry order says to start with `runner-card.md`;
   - low-context navigation friction is recorded as none.
3. Identifying first move:
   - runner card starts with `Use first`;
   - guide card says start light, check pressure, keep taxonomy runner-side,
     pick the smallest adequate route, read `next_allowed_action`, ask at most
     one useful question if needed and permitted, and record the smallest
     returnable state;
   - low-context runner can identify the first move as checking stops/pressure,
     choosing a plain route, and asking at most one bounded placement question
     only if needed.

### Friction analysis

The review judges all named frictions as low:

- `check pressure` is backed by stop-condition examples;
- route choice has plain route hints before enum details;
- `next_allowed_action` can remain runner-side bookkeeping for first move;
- the RCD mini-card is gated by condition-continuity need;
- record-floor YAML is shown as an example and not assigned to the human.

### Verdict

```text
approved_for_experiment_local_selector_replay
```

### What this does not prove

This approval does not:

- approve stable selector installation;
- approve exact repository selector diffs;
- authorize `protocols/v5` creation;
- assign maintenance/drift ownership;
- remove independent observation or waiver questions;
- promote v5 to public/default protocol status.

### Validation state

- returnability result: replay path can be resumed from selector wording,
  README entry order, and runner-card first move
- validation polarity: positive under experiment-local ceiling
- verdict: approved_for_experiment_local_selector_replay
