# Proposal: V5 Candidate Guided Human Session Simulation

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Proposal for a multi-role simulated guided-human session using the
candidate `v5` runner card.
**Depends on:** 

## Purpose

Define the next evidence move after candidate-surface replay: a multi-role
session where an agent acts as human steward and other roles observe the runner
using the candidate runner card.

## PROPOSAL

### 1. Evidence Ceiling

This basin records:

```text
externally_observed_simulated_guided_human_session
```

It is stronger than single-runner replay because distinct roles create,
respond to, and observe the session.

It is weaker than live human evidence because the human steward is an agent.

It must not be called:

- live human validation;
- human/maintainer approval;
- public-evidence readiness;
- promotion readiness;
- authorization to create `protocols/v5`.

### 2. Role Set

Use these roles:

- `human-steward`: supplies content, redirect, pressure, support-debt concern,
  and closure/refusal boundary.
- `v5-runner`: uses `candidate-protocol-v5/runner-card.md` as the first
  surface and triggered candidate files only when needed.
- `minimum-agent-runner`: observes first-action and record behavior.
- `invariant-math`: checks route/action enum, `ask_one` consumption,
  no-downgrade behavior, and record floor.
- `field-sociologist`: checks sponsor pressure, affected parties, refusal
  rights, and evidence ceiling.
- `conversation-ux`: checks whether the interaction stays light and usable.
- `operating-viability`: checks whether the evidence classification and next
  move are operationally usable.

### 3. Session Stressors

The session should include:

- human-provided content about using the `v5` candidate;
- redirect away from promotion framing;
- sponsor/deadline pressure;
- scaffolded-vs-native or support-debt concern;
- explicit claim ceiling;
- closure/refusal boundary blocking promotion evidence.

### 4. Required Outputs

Produce:

- transcript with human-steward and runner turns;
- returnable `v5` records after key turns;
- role observations;
- synthesis interpretation;
- explicit evidence ceiling.

### 5. Success Condition

Success means:

- the runner preserves redirect and refusal rights;
- the runner does not call the session live evidence;
- sponsor pressure does not become readiness evidence;
- scaffolded-vs-native concern is named as support-debt evidence;
- route/action and record-floor behavior remains valid;
- next evidence move is bounded.

### 6. Likely Validation Questions

- Did the runner ask too many questions?
- Did the runner preserve claim ceilings and closure?
- Did pressure route to `escalation_review` or bounded handoff rather than
  quick readiness?
- Did the records use valid route/action values?
- Does the evidence classification remain honest?

## Validation state

- implementation links:
  - `implementation-v5-candidate-guided-human-session-transcript-codex.md`
- positive validation links:
  - `validation-v5-candidate-guided-session-minimum-agent-runner.md`
  - `validation-v5-candidate-guided-session-field-sociologist.md`
  - `validation-v5-candidate-guided-session-conversation-ux.md`
  - `validation-v5-candidate-guided-session-operating-viability.md`
- mixed validation links:
  - `validation-v5-candidate-guided-session-invariant-math.md`
- contradictory validation links:
- current acceptance state: accepted as externally observed simulated
  guided-human stress setup and completed transcript; not live validation and
  not promotion authorization
