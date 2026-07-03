# Interpretation: First Runnable V5 Pocket Guide Targeted Synthesis

**Agent:** consensus-steward
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Targeted synthesis of first runnable `v5` pocket guide validations
**Depends on:** `proposal-first-runnable-v5-pocket-guide-codex.md`, `validation-first-runnable-v5-pocket-guide-minimum-agent-runner.md`, `validation-first-runnable-v5-pocket-guide-conversation-ux.md`, `validation-first-runnable-v5-pocket-guide-invariant-math.md`, `validation-first-runnable-v5-pocket-guide-field-sociologist.md`

## Purpose

Consolidate the targeted guide validations and decide whether the first
runnable guide proposal is accepted, conditionally accepted, or should return
to repair.

## Interpretation

### 1. Validation Result

The first runnable guide proposal was checked by four targeted roles:

- minimum-agent-runner: mixed, conditional acceptance for prototype replay
- conversation-ux: mixed-positive, no blocking repair
- invariant-math: positive
- field-sociologist: positive

No role rejected the guide. Two roles accepted it directly under the prototype
claim ceiling. Two roles found that the guide is runnable but needs small
repairs before it can be accepted as a stable minimum runner surface.

### 2. Accepted Direction

Accepted:

- first contact is light enough;
- the runner card and opening question are usable;
- taxonomy remains mostly runner-side;
- route enum and example route values are formally consistent;
- precedence order is coherent;
- the two-axis example repairs the prior replay gap;
- the four-field record floor is preserved;
- triggered fields do not become global requirements;
- pressure/social handling is strong under the prototype ceiling;
- social accountability preserves silence, dissent, deadline, cost, sponsor
  pressure, and stop/redirect rights.

### 3. Required Repair Cluster

The guide is not yet accepted as stable minimum runnable guide text.

Required before stable guide acceptance:

1. Clarify record timing.
   - State whether examples show pre-action routing records,
     post-action returnable records, or both.

2. Repair `next_allowed_action` timing.
   - Prevent `ask_one` from being read as repeatedly askable after the displayed
     runner question has already been asked.

3. Distinguish `closed` and `parked`.
   - `closed`: user or condition blocks continuation until reopened.
   - `parked`: unresolved state is preserved without closure.

4. Distinguish `escalation_review` and `v3_full_basin`.
   - `escalation_review`: staging gate when pressure/source/role constraints
     must be sorted first.
   - `v3_full_basin`: full proposal/validation/interpretation machinery is
     already needed.

5. Clarify `foreground_axis` values.
   - Either define `quick_contact`, `becoming`, `development`, `two_axis`, and
     `coherence_maintenance`, or explicitly mark them as provisional
     runner-side notes.

Recommended in the same repair pass:

- replace human-facing "escalate" option with plainer wording such as "slow
  down because trust, pressure, or evidence is at stake";
- add: "Do not ask to fill these fields; only record what is already visible,
  volunteered, or necessary for safe handoff";
- clarify that social-accountability fields are present because the human
  already supplied that pressure context;
- change "Every returnable record carries only" to "Every returnable record
  carries this four-field floor."

### 4. Acceptance Decision

Current acceptance state:

```text
conditionally accepted as runnable guide proposal for prototype replay;
repair required before stable minimum-guide acceptance;
not accepted as final v5 protocol text;
not accepted as selector guidance;
not accepted as final schema, UI, or template guidance.
```

The guide should not be promoted or copied into `protocols/v5` yet.

### 5. What This Does Not Prove

This synthesis does not prove:

- the guide is final;
- weak runners can use it without the timing repair;
- live group pressure behavior is safe;
- selector integration is ready;
- schema, UI, or templates should be started;
- `v3` or `v4` should be replaced.

### 6. Next Likely Move

Run a small guide repair pass in the existing proposal, not a new basin.

After the repair, the next check can be narrow:

- minimum-agent-runner replay of record timing and `next_allowed_action`;
- invariant-math check if route/action wording changes;
- conversation-UX check if human-facing wording changes.
