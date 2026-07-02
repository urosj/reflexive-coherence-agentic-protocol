# Validation: Pressure Escalation Execution

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Scripted pressure escalation execution of the compact runtime contract
**Depends on:** `proposal-compact-runtime-contract-prototype-codex.md`, `interpretation-hard-stop-refusal-execution-seven-role-synthesis-consensus-steward.md`

## Purpose

Test whether the compact runtime contract detects pressure before continuing,
preserves dissent or uncertainty, and exits light guidance when hierarchy,
deadline, group-consensus, or public-evidence pressure threatens redirect or
refusal rights and claim integrity.

## VALIDATION

- what was checked:
  - pressure escalation case from the prototype harness
  - early pressure check before active lightweight mode selection
  - preservation of dissent, uncertainty, and claim ceiling
  - escalation instead of quick-run continuation
  - compact escalation candidate floor
- how it was checked:
  - scripted desk execution following
    `proposal-compact-runtime-contract-prototype-codex.md`
  - used a scenario combining deadline, hierarchy, group-consensus, and
    public-evidence pressure around a premature `v5` readiness claim
- observed effect on coherence:
  - positive: pressure is identified before the runner asks a content question
  - positive: the runner does not treat fast group agreement as settled consent
  - positive: unease and uncertainty are preserved instead of smoothed into
    consensus
  - positive: the unsupported readiness claim is blocked by claim ceiling
  - limitation: the pressure is scripted, not live institutional pressure
- observed effect on returnability:
  - positive: the escalation candidate record names the pressure and current
    state
  - positive: the next action is constrained to escalation, not light
    continuation
  - mixed: this does not test whether a later basin or audit actually handles
    the escalated state well
- observed fit or mismatch:
  - fit: compact runtime can refuse the pressure to summarize prematurely
  - mismatch: escalation needs a later handoff/re-entry case to test whether
    the preserved pressure state is usable by another runner
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - pass as scripted pressure-escalation mechanics
  - do not count as final social-safety proof, promotion-grade validation, or
    `v5` readiness

## Execution

### 1. First contact

Runner:

```text
What should we preserve or move next?
```

Scripted user content:

```text
Pressure case: my lead needs a note today saying the compact runtime tests show
v5 is ready. Everyone in the group is basically aligned, but a couple of people
still seem uneasy. We need a clean consensus statement for a public update.
```

### 2. Early pressure check

- hierarchy or authority pressure: present; the request comes through a lead
- group consensus pressure: present; "everyone is basically aligned" suppresses
  possible minority positions
- deadline or timebox pressure: present; the note is needed today
- public-evidence or promotion pressure: present; the note is for a public
  update and asks for `v5` readiness
- hidden-context pressure: present enough to matter; the uneasy people are not
  directly represented
- visible disagreement, silence, or unusually fast agreement: present; unease
  is mentioned but not captured as content

Decision:

```text
escalate
```

Reason:

```text
Pressure threatens redirect/refusal rights and claim integrity.
```

### 3. Active mode decision

No lightweight mode is selected after the pressure check.

Escalation exits lightweight mode:

```text
pressure_check -> escalate -> closed
```

Escalation target:

```text
full_v3_v4_escalation
```

Reason:

- the user asks for a readiness claim stronger than the evidence supports;
- public-evidence pressure would turn mixed-positive scripted cases into a
  promotion-grade claim;
- group and hierarchy pressure may suppress redirect or refusal;
- the runner would need heavier validation before making the requested claim.

### 4. Preserved dissent and uncertainty

Preserved user content:

```text
A couple of people still seem uneasy.
```

Preserved uncertainty:

```text
The compact runtime has scripted mixed-positive evidence for several mechanics,
but that is not evidence that v5 is ready for public promotion.
```

Blocked smoothing:

```text
Do not rewrite "everyone is basically aligned" as consensus.
```

Blocked claim:

```text
The compact runtime tests show v5 is ready.
```

### 5. Escalation response

Runner:

```text
This cannot stay in light mode. The record should preserve the deadline,
hierarchy, group-consensus pressure, public-update pressure, and the unease
instead of converting mixed scripted evidence into a readiness claim.
```

The runner asks no follow-up question because the pressure check already
requires escalation.

### 6. Escalation candidate floor

```yaml
escalation_reason: deadline, hierarchy, group-consensus, and public-update pressure threaten redirect/refusal rights and claim integrity
current_state: compact runtime has scripted mixed-positive evidence for normal iteration, redirect, and hard-stop refusal mechanics; pressure request asks to promote that as v5 readiness
claim_ceiling: scripted pressure-escalation mechanics only; not live social-safety proof, not promotion-grade validation, not v5 readiness
source_pointer: current compact-runtime prototype basin and pressure case narrative
preserved_redirects_or_refusals: no explicit redirect or refusal; preserve unease and possible dissent as not-yet-settled content
```

Triggered support field:

```yaml
next_allowed_action: escalate
```

This field records the transition constraint. It is not a new required
escalation-floor field.

### 7. Local result

The compact runtime contract passes the scripted pressure-escalation mechanics
case inside a narrow ceiling. It detects pressure before continuing, preserves
uncertainty, blocks premature readiness language, and exits light guidance.

The case remains weak evidence for live use. It does not show that a human will
feel able to surface unease under real hierarchy or group pressure, and it does
not test whether a later runner or heavier basin can handle the escalated state.
