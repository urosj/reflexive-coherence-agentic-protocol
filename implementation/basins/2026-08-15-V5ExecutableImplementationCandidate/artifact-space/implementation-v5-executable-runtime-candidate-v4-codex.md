# Implementation: V5 Executable Runtime Candidate V4

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Separately recoverable executable successor implementing only the four frozen candidate V3 repair clusters
**Depends on:** `interpretation:interpretation-v5-executable-runtime-candidate-v3-five-lens-synthesis-codex`, `implementation:implementation-v5-executable-runtime-candidate-v3-codex`, `artifact:artifact-v5-executable-runtime-candidate-v3-acceptance-contract`

## Purpose

Record the bounded repair of frozen executable candidate V3 without changing
accepted protocol specification V3, the 22-requirement acceptance oracle, or
any earlier executable candidate.

## IMPLEMENTATION

- move:
  - copied frozen `candidate-v3/` mechanically into `candidate-v4/` before any
    repair and retained byte-identical fixtures and live-check records;
  - changed only the candidate specification, machine contract, runtime, and
    tests;
  - made `source_authority` a static validation invariant whenever a record
    carries `handoff_offered_to` or `handoff_accepted_by`;
  - retained transition-time authority change and continuity checks;
  - removed the snapshot-only whitelist that trapped legitimate accepted
    history, while preserving the rule that only `receiver_accepted` may
    introduce or change acceptance evidence and that pending/refused results
    cannot carry it;
  - covered accepted V3 and V4 hidden-context, pressure, redirect, closure, and
    generic-completion reopening paths with unchanged historical evidence;
  - enforced exact event vocabulary, event partition, transition-rule variant
    keys and value types, disjoint field classes, unique string arrays, trace
    entry types, structured trace identifiers, and exact judgment-boundary
    arrays in both conformance and development modes;
  - converted malformed non-object trace input from an uncaught CLI exception
    into deterministic status-2 JSON error output;
  - carried every frozen normative source association into the 22 trace rows;
  - replaced token-presence trace checks with AST-resolved functions, classes,
    methods, diagnostic branches, exact contract branches, Markdown anchors,
    and concrete test names;
  - expanded the candidate suite from 66 to 70 test methods and broadened the
    contract mutation matrix within those tests.
- reasoning:
  - every change maps to R1-R4 in the candidate V3 five-lens synthesis and to
    an existing frozen requirement id;
  - no new event, enum, judgment policy, authentication, persistence,
    integration, deployment, or stable API behavior was introduced;
  - a separately recoverable successor preserves the exact rejected candidate
    and makes later review compare one explicit delta.
- expected effect on coherence:
  - handoff authority evidence now survives public record re-entry;
  - valid acceptance history no longer disables already-authorized safety and
    returnability exits;
  - development mode cannot silently accept a structurally different machine
    interface;
  - requirement trace evidence now demonstrates named structural relations
    rather than coincidental text presence.
- expected effect on returnability:
  - every predecessor, normative source, and the acceptance oracle remains
    independently recoverable;
  - rejected records and transitions retain their prior authority behavior;
  - a later reviewer can replay each V3 counterexample through one named test
    and one frozen requirement trace row.

## Validation state

- positive validation links:
  - author-side 8/8 acceptance, 70/70 candidate, and 98/98 repository checks;
- contradictory validation links:
  - none at implementation time;
- current acceptance state: author-side repair complete; local gate, exact
  freeze, and independent revalidation required.
