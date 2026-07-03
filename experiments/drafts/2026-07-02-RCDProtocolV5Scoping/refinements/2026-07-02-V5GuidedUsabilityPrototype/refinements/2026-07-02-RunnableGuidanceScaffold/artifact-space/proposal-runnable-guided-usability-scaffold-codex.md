# Proposal: Runnable Guided Usability Scaffold

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Next executable move from the parent guided-usability interpretation
**Depends on:** `../../artifact-space/interpretation-guided-usability-prototype-before-v5-pocket-consensus-consensus-steward.md`

## Purpose

Define a runnable guided-usability scaffold that a weak agent or human
facilitator can execute from the artifact alone. The scaffold tests the path
from conversational contact to minimal record, re-entry cue, and escalation
decision before any `v5` pocket is designed.

## PROPOSAL

### 1. Claim ceiling

This proposal creates a candidate runnable scaffold for guided usability.

It does not:

- define `v5`;
- validate guided usability as sufficient;
- promote any artifact into a protocol pocket;
- replace full basin/audit structure when escalation triggers fire.

Allowed output language: `working record`, `candidate frame`, `needs
escalation`, `parked record`, `insufficient contact`.

Disallowed output language: `validated`, `complete`, `v5-ready`, `final
protocol`, `consensus` unless an explicit validation artifact supports the
claim.

### 2. Runnable surface

Every run follows this surface:

```text
mode selection -> guided exchange -> minimal record -> re-entry check -> escalation decision
```

The core conversational loop is:

```text
ask -> receive content/redirect/refusal -> reflect -> capture -> check -> continue/stop/escalate
```

Turn rule:

- ask one question by default;
- ask two only when the second is a short clarification needed to prevent loss;
- never bundle an audit checklist into a single conversational turn;
- reflect the human's intent before classifying it;
- mark agent-added structure as scaffold.

Every capture ends with this check or equivalent:

```text
Is this accurate, wrong, or missing something?
```

### 3. Modes

`quick_pulse`

- Purpose: shortest path to a returnable record.
- Timebox: target 5 minutes; fail above 8 minutes without a usable record.
- Allowed output: one current issue, claim ceiling, next move, stop or
  escalation state.
- Forbidden output: basin structure, validation claim, protocol promotion.

`guided_human_content`

- Purpose: conversational elicitation before any template is used.
- Timebox: target 20 minutes; fail above 30 minutes without an explicit parked
  record.
- Human owns substance; agent owns scaffold labels and capture checks.

`template_assisted_comparator`

- Purpose: run the same case through a template to compare capture loss.
- Required comparison: lost content, distorted content, premature categories,
  false completeness, time burden, returnability.
- Failure mode to report plainly: template completion replaced contact.

`agentic_basin_creation`

- Purpose: allow an agent to propose basin structure from weak signals only
  after escalation criteria are met.
- Required marking: every agent-added distinction must be labeled `scaffold`.
- Forbidden output: treating agent scaffold as human content.

`full_audit_promotion`

- Purpose: enter heavier basin/audit structure only through an explicit trigger.
- Required entry record: trigger, cost case, risk of not escalating, target
  mode, and claim ceiling.
- Forbidden output: silent promotion from a quick or guided run.

### 4. Minimal record schema

Each run must produce a record that can be read without the full transcript.

```yaml
mode:
date:
participants_or_roles:
social_condition:
owner:
deadline:
initial_prompt:
human_stated_aim_or_condition:
current_frame:
human_content:
human_redirects:
human_refusals:
wrong_question_events:
agent_reflection:
agent_added_scaffold:
captured_distinctions:
loss_check:
open_uncertainty:
claim_ceiling:
next_move:
escalation_triggered:
escalation_reason:
escalation_cost_case:
stop_reason:
re_entry_prompt:
```

Record rule:

- every captured line must be grounded in something the human said or marked as
  agent scaffold;
- redirects, refusals, skipped questions, and wrong-question events are data,
  not errors;
- if contact is partial, preserve partiality instead of filling empty structure.

### 5. Entry, capture, re-entry, and escalation gates

Entry gate:

- case, actor type, and starting mode are declared.

Contact gate:

- the human aim, condition, concern, or objection is intelligible enough to
  continue.

Capture gate:

- minimal record is completed with human content and scaffold separated.

Loss gate:

- compression from transcript to record includes an explicit loss check.

Re-entry gate:

- a second human or weak agent can recover the live issue, owner, deadline,
  next action, and escalation state from the minimal record without the
  transcript.

Escalation gate:

- trigger is logged with reason, target mode, and cost case.

Promotion gate:

- all validation cases pass and a separate promotion artifact is created.
  Passing this scaffold never automatically creates `v5`.

### 6. Stop conditions

Stop when:

- the human refuses and does not choose an alternate path;
- the human says the question is wrong and no better frame can be named;
- contact is established and the minimal record is sufficient;
- turn or time budget is reached;
- repeated redirect shows mode mismatch;
- the record cannot support re-entry;
- the agent cannot preserve redirects or distinguish scaffold from content;
- the scaffold is producing boilerplate, overclaiming, or mode drift;
- authority, deadline, ownership, or accountability pressure changes the risk
  class.

When stopping under pressure, produce a parked record that says what was
preserved, what was lost, and what the next actor should not assume.

### 7. Escalation triggers

Escalate when any of these are present:

- unresolved contradiction or unstable claim boundary;
- basin-worthy claim or audit/promotion need;
- contested ownership or irreversible decision;
- role handoff with material context risk;
- repeated redirect, refusal, or question failure;
- agent scaffold becomes indistinguishable from human content;
- claim exceeds available evidence;
- record cannot support re-entry;
- weak agent produces boilerplate, overclaiming, or mode drift;
- team, authority, deadline, or accountability pressure changes risk class.

Escalation economics must be explicit:

```text
extra time/artifact burden -> risk of not escalating -> trigger source -> target mode
```

### 8. Sample scripts

Ordinary quick pulse:

```text
Agent: What is the smallest issue you need this session to preserve?
Human: ...
Agent: I hear [human content]. Scaffold: this looks like [candidate frame].
       Is that accurate, wrong, or missing something?
Agent record: mode=quick_pulse; claim_ceiling=working record; next_move=...
```

Human redirect:

```text
Agent: What decision is this for?
Human: That is not the right question.
Agent: I will record that as a redirect. What is the better question or frame?
Agent record: human_redirects=[original objection]; agent_added_scaffold=[none or marked].
```

Human refusal:

```text
Agent: What part should be captured?
Human: I do not want to answer that.
Agent: I will stop that line. Do you want to choose another path, park this,
       or stop entirely?
Agent record: human_refusals=[what was refused]; stop_reason=...
```

Template-capture comparator:

```text
Run A: conversational loop produces minimal record.
Run B: template slots are filled for the same case.
Compare: lost, distorted, prematurely categorized, falsely completed, slower,
or less returnable.
```

Escalation:

```text
Agent: This now involves contested ownership and an irreversible decision.
       I cannot keep this in quick mode without overclaiming. I am parking a
       record and escalating to full audit/promotion mode.
```

Low-context re-entry:

```text
New actor receives only the minimal record.
New actor must name the live issue, owner, deadline, next turn, and escalation
state, with no more than one material loss.
```

### 9. Validation cases

The scaffold must be tested against:

- solo human;
- human plus agent;
- weak agent execution from artifact alone;
- agent-only basin creation;
- team handoff;
- deadline-constrained run;
- unequal-authority redirect-rights case;
- template-assisted comparator against the same case.

### 10. PH-3 axis commitments

Boundary:

- mode boundaries, claim ceiling, scaffold ownership, and redirect rights are
  explicit.

Flow:

- the loop is conversational and bounded by one-question cadence, reflection,
  capture, and check.

Phase:

- entry, contact, capture, loss, re-entry, escalation, and promotion gates are
  named and non-silent.

Scale:

- validation must cover solo, paired, weak-agent, agent-only, team, deadline,
  hierarchy, and template-comparator cases.

Stability:

- stability is measured by returnable records, visible uncertainty, handoff
  quality, and refusal to overclaim.

### 11. Pass/fail criteria

Pass only if:

- human content remains recognizable;
- agent scaffold is visibly marked;
- redirects, refusals, and wrong-question events survive;
- the record is returnable without the transcript;
- the next move is executable;
- claim ceiling is retained;
- escalation fires when required;
- weak agents avoid boilerplate and premature synthesis;
- a re-entry actor recovers state with no more than one material loss.

Fail if:

- template completion replaces contact;
- human content is rewritten as agent synthesis;
- redirects disappear or are cleaned into false agreement;
- group or hierarchy cases produce apparent consensus without recording
  pressure;
- time pressure rewards completion over uncertainty;
- mode promotion occurs without a gate;
- the artifact implies `v5` readiness.

## Validation state

- implementation links: none yet
- positive validation links:
  - `validation-runnable-guided-usability-scaffold-basin-engineer.md`
  - `validation-runnable-guided-usability-scaffold-conversation-ux.md`
  - `validation-runnable-guided-usability-scaffold-invariant-math.md`
  - `validation-runnable-guided-usability-scaffold-field-sociologist.md`
  - `validation-runnable-guided-usability-scaffold-operating-viability.md`
  - `validation-runnable-guided-usability-scaffold-learning-facilitator.md`
  - `validation-runnable-guided-usability-scaffold-minimum-agent-runner.md`
  - `validation-quick-pulse-execution-codex.md`
  - `validation-human-redirect-execution-codex.md`
  - `interpretation-human-redirect-execution-seven-role-synthesis-codex.md`
  - `validation-refusal-stop-execution-codex.md`
  - `interpretation-refusal-stop-execution-seven-role-synthesis-codex.md`
  - `validation-hard-stop-refusal-execution-codex.md`
  - `interpretation-hard-stop-refusal-execution-seven-role-synthesis-codex.md`
  - `validation-low-context-reentry-hard-stop-refusal-codex.md`
  - `interpretation-low-context-reentry-hard-stop-refusal-seven-role-synthesis-codex.md`
  - `validation-externalized-reentry-guidance-hard-stop-refusal-codex.md`
  - `interpretation-externalized-reentry-guidance-hard-stop-refusal-focused-synthesis-codex.md`
  - `interpretation-execution-cases-mixed-results-review-codex.md`
  - `interpretation-guided-usability-essential-findings-for-v5-codex.md`
- contradictory validation links:
  - `validation-bare-metadata-reentry-hard-stop-refusal-codex.md`
  - `interpretation-bare-metadata-reentry-hard-stop-refusal-focused-synthesis-codex.md`
- current acceptance state: conditionally accepted as initial runnable proposal;
  quick-pulse, scripted redirect, scripted refusal-to-park, and scripted
  hard-stop refusal execution have mixed-positive runs; coached low-context
  re-entry and externalized-guidance re-entry have mixed-positive
  boundary-preservation evidence; bare-metadata re-entry is mixed-negative and
  shows non-eliciting continuation needs an explicit runner contract; the local
  micro-test sequence has been harvested for parent `v5` scoping; split repair
  comparison is optional hardening; live redirect, weak-agent, deadline,
  template, and unequal-authority cases remain open
