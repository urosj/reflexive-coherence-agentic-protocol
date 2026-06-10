# Validation-In-Use Template

Filename pattern: `validation-<subject-slug>-<actor-slug>.md`

**Agent:** [agent name]
**Date:** [YYYY-MM-DD]
**Status:** Draft | Recorded | Reopened | Deprecated
**Aspect:** Validation
**Scope:** Validate implementation behavior in live use after implementation
**Depends on:** [implementation artifact being evaluated]

Subject slug rule: derive the subject slug from the implementation chain being evaluated and keep it stable across in-use follow-ups.

## Purpose

Record what happened when an implemented artifact was actually used, not just whether the implementation looked coherent at review time.

## When To Use

- after an implementation artifact exists and has been exercised in a real or realistic basin flow
- when you need to record observed effects, friction, and reopening signals

## Not For

- replacing ordinary proposal or implementation validation
- scorecards, dashboards, or automated governance in v1

## In-Use Context

- target implementation artifact(s):
- where it was used:
- usage window:
- expected behavior before use:

## Observed Effects

- what worked as expected:
- what drift or friction appeared:
- what surprised you:

## Tensions And Reopening

- new or increased tensions observed:
- does this reopen the implementation chain: yes | no | maybe
- if reopen, what should be reopened first:
- if not reopen, why current behavior is acceptable:

## Relation To Prior Validation

- which earlier validation(s) this extends:
- what changed since earlier validation:

## Suggested Continuation

- immediate next move:
- follow-up validation needed:
- notes for weaker-agent re-entry:

## Output Quality Check

- clear implementation link included:
- observed-use evidence included:
- reopening decision included:
- next move included:
