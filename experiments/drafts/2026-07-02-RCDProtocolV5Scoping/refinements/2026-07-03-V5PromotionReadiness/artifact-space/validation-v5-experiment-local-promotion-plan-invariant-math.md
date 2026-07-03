# Validation: V5 Experiment Local Promotion Plan

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant validation of the experiment-local promotion plan.
**Depends on:** `proposal-v5-experiment-local-promotion-plan-codex.md`

## Purpose

Check whether the plan preserves accepted route/action and record-floor
invariants in candidate file purposes, evidence mapping, and replay coverage.

## VALIDATION

- what was checked:
  - route/action table purpose
  - closed route and action enum intent
  - transition coverage
  - four-field record floor
  - triggered-field separation
  - no-promotion boundary
  - replay ability to detect invariant violations
- how it was checked:
  - independent invariant-math review of the promotion-plan proposal
- observed effect on coherence:
  - positive: the plan preserves route/action table purpose, closed-enum
    intent, four-field floor, triggered-field separation, and experiment-local
    boundary
  - positive: replay artifacts remain in the experiment area
- observed effect on returnability:
  - positive: transition action coverage is named
  - positive after repair: replay outputs now require exact floor fields,
    enum validity checks, invalid enum rejection, `ask_one` consumption,
    no-downgrade checks, and state preservation
- observed fit or mismatch:
  - fit: pass for planning
  - carry-forward boundary: replay evidence cannot satisfy Gate D until the
    added invariant assertions are actually executed
- returnability result: positive
- validation polarity: positive
- verdict:
  - accept as an experiment-local promotion plan
  - `protocols/v5` remains blocked
