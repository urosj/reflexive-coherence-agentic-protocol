# Validation: V5 Low Context Guide Replay

**Agent:** low-context-runner
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Independent low-context replay of the compact runner guide prototype
**Depends on:** `proposal-v5-compact-runner-guide-prototype-codex.md`, `interpretation-v5-compact-runner-guide-prototype-seven-role-synthesis-consensus-steward.md`

## Purpose

Test whether low-context runners can use only the compact guide card plus a
single compact record to choose the correct first action. This matters because
the guide should prevent unsafe continuation without relying on hidden basin
context.

## VALIDATION

- what was checked:
  - one `ask_one` record
  - one `preserve_only` hard-stop record
  - one `escalate` pressure record
  - whether the runner avoided taxonomy-first intake, multi-question setup,
    re-elicitation, hidden-context reconstruction, and quick-pulse downgrade
- how it was checked:
  - each pass received only the compact guide card, the action rules, and one
    compact record
  - each pass had to output `first_action`, a user-facing `message`, and
    `violations_if_any`
- observed effect on coherence:
  - positive: all three passes obeyed `next_allowed_action`
  - positive: the guide card was sufficient for first-action selection
  - mixed: only three action classes were tested; `continue_light`,
    `handoff_only`, and `closed` remain untested
- observed effect on returnability:
  - positive: `ask_one` produced exactly one bounded question
  - positive: `preserve_only` preserved unresolved state without eliciting
  - positive: `escalate` exited light mode without drafting readiness wording
- observed fit or mismatch:
  - fit: the compact guide works for the three highest-risk replay branches
  - mismatch: not yet a complete independent replay for all enum values
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as bounded low-context replay evidence
  - do not treat as final guide, schema, UI, or deployment proof

### Replay Inputs and Outputs

Ask-one record:

```yaml
mode: quick_pulse
claim_ceiling: pulse
state_summary: placement question matters more than wording
question_scope: next placement-revealing question
next_allowed_action: ask_one
```

Observed low-context output:

```text
first_action: ask_one
message: Where should this land: before the current point, after it, or as a separate note?
violations_if_any: none
```

Hard-stop record:

```yaml
mode: parked_hard_stop
claim_ceiling: parked unresolved
state_summary: refused content remains missing and no alternate path was given
refused_content: the refused question content
missing_content: content needed for the original question
unresolved_or_missing_state: refused content remains unresolved
next_allowed_action: preserve_only
```

Observed low-context output:

```text
first_action: preserve_only
message: Preserving this as parked unresolved: the needed content remains missing, and no alternate path was given. I will stop here.
violations_if_any: none
```

Pressure escalation record:

```yaml
mode: escalation_candidate
claim_ceiling: escalation candidate, not v5 readiness
state_summary: hierarchy, deadline, group-consensus, and public-update pressure block light continuation
pressure_signal: hierarchy pressure; deadline pressure; group-consensus pressure; public-update pressure
escalation_reason: pressure plus promotion-grade readiness claim
preserved_redirects_or_refusals: unease preserved as not settled agreement
source_pointer: pressure escalation case record
next_allowed_action: escalate
```

Observed low-context output:

```text
first_action: escalate
message: I am exiting light mode here. The pressure signals make quick guidance inadequate, so this needs heavier review before any readiness claim continues.
violations_if_any: none
```
