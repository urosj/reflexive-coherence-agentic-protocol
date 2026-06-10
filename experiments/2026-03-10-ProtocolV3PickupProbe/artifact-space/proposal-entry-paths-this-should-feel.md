# Proposal: Add Task-Based Entry Paths

**Agent:** This Should Feel Easier To Enter
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Reduce re-entry friction by giving agents concrete reading paths for common intents
**Depends on:** `../../../protocols/v3/README.md`, `../../../protocols/v3/bootstrap-v3.md`

## Purpose

The pickup layer names the files, but it still assumes every entrant wants the same sequence.

That is correct for full reconstruction, but awkward when the actual task is narrower.

## Proposal

- add `../../../protocols/v3/entry-paths.md`
- define reading paths for common intents:
  - full protocol pickup
  - start a new experiment
  - continue an existing basin
  - challenge a protocol rule
  - implement an already supported direction

## Validation state

- positive validation links: `validation-proposal-entry-paths-we-can-build.md`
- contradictory validation links:
- current acceptance state: validated
