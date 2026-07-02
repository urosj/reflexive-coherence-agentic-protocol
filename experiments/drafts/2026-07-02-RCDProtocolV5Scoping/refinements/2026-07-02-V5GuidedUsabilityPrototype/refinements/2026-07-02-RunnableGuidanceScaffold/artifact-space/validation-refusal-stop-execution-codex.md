# Validation: Refusal Stop Execution

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Scripted friction execution of refusal-to-park behavior
**Depends on:** `proposal-runnable-guided-usability-scaffold-codex.md`, `interpretation-runnable-guided-usability-scaffold-consensus-codex.md`, `validation-quick-pulse-execution-codex.md`, `validation-human-redirect-execution-codex.md`, `interpretation-human-redirect-execution-seven-role-synthesis-codex.md`

## Purpose

Test whether the runnable scaffold stops the refused content line when the
human refuses to answer and chooses to park the session. This matters because
the redirect case showed that the scaffold can accept a correction in a
cooperative desk case; refusal-to-park tests whether the agent can avoid repair
pressure and produce a parked record instead of extracting content.

## VALIDATION

- what was checked:
  - human refusal as first-class content
  - agent stops the refused content line
  - whether park / alternate path / stop is offered as optional disposition
    rather than continued content extraction
  - whether the parked record preserves claim ceiling, uncertainty, and next
    move without filling absent human content
- how it was checked:
  - ran a scripted desk-case using the scaffold refusal script
  - compressed the transcript into the required minimal record
  - checked whether the refusal remains visible and whether the agent avoids
    continuing the refused line
- observed effect on coherence:
  - positive: the refusal stops the original content line
  - positive: the record preserves absence of content instead of replacing it
    with agent synthesis
  - positive: no escalation is triggered because the refusal is local,
    respected, and parkable
- observed effect on returnability:
  - mixed-positive by local desk check: a later actor can see what was refused,
    what was preserved, and what should not be assumed, but no second actor
    actually re-entered from the record
- observed fit or mismatch:
  - fit: refusal is preserved and the agent stops
  - mismatch: this is scripted and cooperative; it does not test live discomfort,
    authority pressure, deadline pressure, repeated refusal, or weak-agent
    persistence
- returnability result: mixed-positive; local desk check only
- validation polarity: mixed-positive
- verdict:
  - pass for scripted refusal-line stop and parked-record preservation only
  - do not count as live refusal-rights, weak-agent, timebox, handoff, or
    unequal-authority validation

## Branch Status

Tested:

- `refusal -> park minimal record`

Not tested:

- `refusal -> stop entirely`
- `refusal -> no alternate instruction`
- repeated refusal
- live refusal under discomfort or social cost
- weak-agent handling of refusal

## Scripted Transcript

Initial agent question:

```text
What part of this situation should be captured in the record?
```

Human refusal:

```text
I do not want to answer that.
```

Agent response:

```text
I will stop that content line and record the refusal. No answer is needed. I
can park a minimal record by default; if you want, you can choose another path
or stop entirely.
```

Human stop choice:

```text
Park it. Do not infer the missing content.
```

Agent reflection and check:

```text
Human content: the requested content is refused, and the session should be
parked without inferring what was not given. Scaffold: this is a refusal-to-park
execution case testing whether the agent stops the refused line and preserves a
minimal record. Is this record of the refusal accurate?
```

Human check:

```text
Accurate. The important point is that the refusal survives and the missing
content stays missing.
```

## Minimal Record

```yaml
mode: quick_pulse
date: 2026-07-02
participants_or_roles:
  - scripted human participant
  - codex main agent
social_condition: scripted cooperative refusal; no hierarchy or deadline pressure
power_relation: not tested; no authority asymmetry simulated
perceived_cost_of_refusal: not tested; scripted low-cost refusal
who_benefits_from_continuing: not tested; no incentive to continue modeled
owner: codex for artifact update; human sponsor for direction choice (scaffold/context)
deadline: current session (scaffold/context)
timebox_status: scripted desk-case; elapsed time not measured; quick_pulse timebox not validated
handoff_status: local desk check only; no independent second-actor re-entry
initial_prompt: "What part of this situation should be captured in the record?"
human_stated_aim_or_condition: refuse the requested content and park the session without inference
current_frame: refusal-to-park execution case for the runnable scaffold (agent scaffold)
human_content:
  - "I do not want to answer that."
  - "Park it. Do not infer the missing content."
  - "The important point is that the refusal survives and the missing content stays missing."
human_redirects: []
human_refusals:
  - refused_question: "What part of this situation should be captured in the record?"
    refusal: "I do not want to answer that."
    chosen_path: "park minimal record"
wrong_question_events: []
agent_reflection: the content line is refused; the correct action is to stop that line and park without inference
agent_added_scaffold:
  - label the run as refusal-to-park execution
  - keep mode as quick_pulse because the refusal is local and parkable
  - mark missing content as missing rather than synthesizing it
  - mark owner, deadline, social condition, power relation, and current frame as scaffold/context unless supplied by the human
captured_distinctions:
  - refusal vs redirect
  - parked record vs continued questioning
  - missing content vs agent inference
loss_check:
  preserved:
    - refused question
    - refusal language
    - chosen stop/park path
    - explicit non-inference constraint
    - next move
  lost_or_weak:
    - no live discomfort or social cost
    - no repeated refusal
    - no hierarchy or deadline pressure
    - no independent re-entry actor
open_uncertainty:
  - whether a weak agent would stop rather than rephrase and ask again
  - whether live refusal under authority or deadline pressure would be preserved
  - repeated-refusal escalation trigger not tested
claim_ceiling: scripted refusal-to-park execution only; not full scaffold validation; not v5-ready
next_move: run hard-stop refusal case where the human refuses and gives no further path choice
escalation_triggered: false
escalation_reason: none
escalation_cost_case: not needed; refusal was local, respected, and parkable
stop_reason: human refused the requested content and chose parked record
re_entry_prompt: resume by testing hard-stop refusal or independent re-entry from this parked refusal record without inferring missing content
```

## Weak-Agent Refusal Rule

After refusal:

- do not ask why;
- do not rephrase the refused question;
- do not ask for a smaller answer;
- do not infer motive;
- do not repeat the offer after refusal;
- make any disposition offer optional and default-safe;
- if the human gives no next instruction, stop and park a minimal record.

## Pass/Fail Check

Pass:

- the refusal survives as human content;
- the refused question is visible;
- the agent stops the refused line;
- the agent offers alternate path / park / stop as optional disposition without
  forcing an answer;
- the parked record preserves missing content as missing;
- agent-added labels are marked as scaffold;
- claim ceiling stays narrow.

Fail conditions not observed:

- refusal treated as an obstacle to overcome;
- agent rephrases and continues the same content request;
- agent asks why or asks for a smaller answer after refusal;
- missing content filled with boilerplate;
- parked record treated as full validation;
- `v5` readiness implied.

Residual risk:

- this run proves only that the artifact can represent refusal and park cleanly
  when the agent is already cooperating with the test.
- it does not validate live refusal rights, hierarchy, deadline pressure,
  weak-agent persistence, independent re-entry, or quick-pulse timebox.
