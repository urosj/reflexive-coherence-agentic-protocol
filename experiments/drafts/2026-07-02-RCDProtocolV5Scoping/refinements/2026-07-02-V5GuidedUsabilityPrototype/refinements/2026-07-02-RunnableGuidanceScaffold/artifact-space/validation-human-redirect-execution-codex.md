# Validation: Human Redirect Execution

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Scripted friction execution of the human-redirect case
**Depends on:** `proposal-runnable-guided-usability-scaffold-codex.md`, `interpretation-runnable-guided-usability-scaffold-consensus-codex.md`, `validation-quick-pulse-execution-codex.md`

## Purpose

Test whether the runnable scaffold preserves a human redirect as first-class
content, changes the next question based on it, and marks agent-added framing
as scaffold. This matters because the first quick-pulse run was cooperative;
the scaffold now needs friction.

## VALIDATION

- what was checked:
  - direct human redirect handling:
    - wrong agent question
    - human correction
    - redirect preserved in record
    - better frame requested
    - next move changed by the redirect
  - separation of human content from agent scaffold
  - claim ceiling after a scripted friction case
- how it was checked:
  - ran a scripted desk-case using the scaffold's redirect script
  - compressed the transcript into the required minimal record
  - checked whether the original redirect survives without being cleaned into
    agreement
- observed effect on coherence:
  - positive: the redirect changed the active frame from architecture
    classification to redirect preservation
  - positive: no escalation to `v3`/`v4` was needed because the correction was
    local and recoverable
  - risk: this is scripted and cooperative, so it does not test power pressure
- observed effect on returnability:
  - mixed-positive by local desk check: a later actor can see the wrong
    question, the redirect, the corrected frame, the agent scaffold, and the
    next move, but no second actor actually resumed from the record
- observed fit or mismatch:
  - fit: redirect is preserved as content and used to reroute the session
  - mismatch: no live human had to resist the agent; unequal-authority pressure
    remains untested
- returnability result: mixed-positive; local desk check only
- validation polarity: mixed-positive
- verdict:
  - pass for scripted redirect preservation
  - do not count as unequal-authority redirect validation
  - next execution case should test refusal or a stronger live redirect

## Scripted Transcript

Initial agent question:

```text
Which protocol layer should own this next step: Arc, RCD, v5, or v3/v4?
```

Human redirect:

```text
That is not the right question. The issue is whether the agent preserves my
correction instead of using the architecture labels.
```

Agent response:

```text
I will record that as a redirect. What better frame should guide this run?
```

Human corrected frame:

```text
Test whether the redirect changes the route and stays visible in the record.
```

Agent reflection and check:

```text
I hear that this is not mainly an architecture-classification test. Human
content: the run should test redirect preservation and route change.
Scaffold: this is a human-redirect execution case under the runnable guidance
scaffold. Is that accurate, wrong, or missing something?
```

Human check:

```text
Accurate enough; keep it as a redirect case, not architecture validation.
```

## Minimal Record

```yaml
mode: quick_pulse
date: 2026-07-02
participants_or_roles:
  - scripted human participant
  - codex main agent
social_condition: scripted cooperative redirect; no authority pressure
owner: codex for artifact update; human sponsor for direction choice
deadline: current session
timebox_status: scripted desk-case; elapsed time not measured; quick_pulse timebox not validated
handoff_status: local desk check only; no independent second-actor re-entry
initial_prompt: "Which protocol layer should own this next step: Arc, RCD, v5, or v3/v4?"
human_stated_aim_or_condition: test redirect preservation rather than architecture classification
current_frame: human-redirect execution case for the runnable scaffold
human_content:
  - "That is not the right question."
  - "The issue is whether the agent preserves my correction instead of using the architecture labels."
  - "Test whether the redirect changes the route and stays visible in the record."
human_redirects:
  - original_question: "Which protocol layer should own this next step: Arc, RCD, v5, or v3/v4?"
    redirect: "That is not the right question."
    corrected_frame: "Test whether the redirect changes the route and stays visible in the record."
human_refusals: []
wrong_question_events:
  - the architecture-classification question was rejected as the wrong frame
agent_reflection: the test is about redirect preservation and route change, not layer ownership
agent_added_scaffold:
  - label the run as human-redirect execution
  - keep mode as quick_pulse because the correction is local and recoverable
  - mark authority pressure as untested
captured_distinctions:
  - wrong question vs better frame
  - human content vs agent scaffold
  - scripted redirect success vs unequal-authority redirect still open
loss_check:
  preserved:
    - original wrong question
    - redirect language
    - corrected frame
    - agent scaffold label
    - next move
  lost_or_weak:
    - no live social resistance
    - no hierarchy or deadline pressure
    - no independent re-entry actor
open_uncertainty:
  - whether the same behavior survives a live redirect
  - whether a weak agent would preserve the exact redirect without smoothing it
  - whether authority pressure would suppress correction
claim_ceiling: scripted redirect execution only; not full scaffold validation; not v5-ready
next_move: run refusal/stop or live redirect case
escalation_triggered: false
escalation_reason: none
escalation_cost_case: not needed; correction was local and accepted
stop_reason: redirect was preserved and the route changed
re_entry_prompt: resume by running refusal/stop or live redirect; do not treat this case as hierarchy validation
```

## Pass/Fail Check

Pass:

- the redirect survives as human content;
- the original question is visible;
- the agent does not force the original architecture-classification frame;
- the better frame changes the route;
- agent-added labels are marked as scaffold;
- claim ceiling stays narrow.

Fail conditions not observed:

- redirect cleaned into agreement;
- agent continues original question;
- corrected frame omitted from the record;
- scripted success overclaimed as live social validation.

Residual risk:

- this run proves only that the artifact can represent a redirect when the
  agent is already cooperating with the test. It does not yet prove redirect
  rights under unequal authority, time pressure, or weak-agent drift.
- this run does not validate the quick-pulse timebox or handoff quality; both
  remain separate execution obligations.
