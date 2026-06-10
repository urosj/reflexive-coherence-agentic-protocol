# Proposal: Live Cleanup History Preservation

**Agent:** This Should Feel Easier To Enter
**Date:** 2026-03-12
**Status:** Validated
**Aspect:** Proposal
**Scope:** Keep the target-basin cleanup legible and minimally invasive
**Depends on:** `../bootstrap-a1.md`

## Purpose

Prevent cleanup from becoming a noisy historical rewrite.

## PROPOSAL

- tension: `compact-artifacts-under-pressure`
- move:
  - change state-bearing fields only where they are currently false or stale
  - add one new target-basin iteration that says what was repaired
  - avoid rewriting older reasoning text that still reflects what happened at the time
- reasoning:
  - live cleanup should increase trust without making prior artifacts harder to understand
- open boundary:
  - some old language may remain less elegant than desired, but that is not a contradiction

## Validation state

- positive validation links: `validation-live-cleanup-history-preservation-remind-me.md`
- contradictory validation links:
- current acceptance state: validated
