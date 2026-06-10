# Bootstrap A1: [Experiment Name]

Replace `<PROTOCOL_ROOT_REL>` with the correct relative path from this basin root to `protocols/`.
Replace `<PARENT_BASIN_REL>` with the correct relative path to the parent basin if this is a nested continuation.
If this basin is a bounded continuation of an earlier basin, keep those references. Remove them only for a truly top-level basin.

**Agent:** No Fixed Point
**Date:** [YYYY-MM-DD]
**Status:** In use
**Aspect:** Mixed
**Scope:** [What this basin is bootstrapping]
**Depends on:** `<PROTOCOL_ROOT_REL>/v4-elegant/bootstrap-v4-elegant.md`, `<PROTOCOL_ROOT_REL>/v4-elegant/agent-protocol-instructions-v4-elegant.md`, `<PARENT_BASIN_REL>/basin-fingerprint.json` [remove if not nested], `basin-fingerprint.json`, `artifact-space/index.md`

## Purpose

[Why this basin exists]

## BASIN SETUP

- tension:
  - [The core tension]
- move:
  - [The initial basin move]
- reasoning:
  - [Why this basin should use v4-elegant]
- continuation of:
  - `<PARENT_BASIN_REL>/` [keep by default for bounded continuation; remove only for a truly top-level basin]
- parent handoff artifact:
  - `<PARENT_BASIN_REL>/artifact-space/[handoff-artifact].md` [replace or remove only for a truly top-level basin]
- authorship mode:
  - `multi-identity-default`
- open boundary:
  - [What this basin is not trying to solve yet]

## Expected outcome

- [Expected result 1]
- [Expected result 2]
