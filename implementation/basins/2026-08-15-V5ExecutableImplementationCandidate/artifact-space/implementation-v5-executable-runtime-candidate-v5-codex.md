# Implementation: V5 Executable Runtime Candidate V5

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Separately recoverable executable successor implementing only candidate V4 repair clusters R5-R8
**Depends on:** `interpretation-v5-executable-runtime-candidate-v4-five-lens-synthesis-codex.md`, `implementation-v5-executable-runtime-candidate-v4-codex.md`, `artifact-v5-executable-runtime-candidate-v4-freeze.md`, `artifact-v5-executable-runtime-candidate-v3-acceptance-contract.md`

## Purpose

Record the bounded repair of frozen executable candidate V4 without changing
accepted protocol specification V3, the 22-requirement oracle, or any earlier
executable candidate.

## IMPLEMENTATION

- move:
  - copied frozen `candidate-v4/` mechanically into `candidate-v5/` before any
    semantic edit;
  - changed only the candidate specification, contract trace links, runtime,
    and tests; fixtures and live-check records remain byte-identical;
  - R5: added a static same-record invariant requiring literal equality when
    `handoff_offered_to` and `handoff_accepted_by` coexist, including re-entry,
    terminal, and later-egress negatives;
  - R6: allowed `handoff_offered` to retire obsolete acceptance evidence only
    while consuming a conforming non-pending `handoff_ready` record into a new
    protected pending handoff; weaker-event removal remains rejected;
  - R7: added a canonical fingerprint over every consumed closed-interface
    value and require it in both conformance and development modes;
  - R7: froze library and CLI mutations for field substitution, protected-state
    authorization changes, event repartition, and compatibility weakening;
  - R8: changed trace test resolution from arbitrary test-instance attributes
    to the methods actually collected by `unittest.TestLoader` and froze helper
    and lifecycle names as false-evidence mutations;
  - expanded the candidate suite from 70 to 72 test methods and linked the new
    lifecycle regressions from the relevant requirement-trace rows.
- reasoning:
  - every change maps to R5-R8 and to acceptance requirements frozen before
    candidate V3 implementation;
  - the explicit new-handoff exception reconciles historical provenance with
    the already-authorized start of a later lifecycle without allowing weak
    events to alter acceptance evidence;
  - one interface digest closes coordinated value substitutions without
    hard-coding policy beyond the reviewed closed machine surface;
  - collected test identity makes trace evidence falsifiable without turning
    trace tooling into a new runtime feature.
- expected effect on coherence:
  - retained handoff labels cannot contradict one another;
  - accepted history remains returnable into a later named handoff;
  - development mode cannot redefine the interface consumed by the runtime;
  - trace rows cannot count helpers or lifecycle hooks as executable evidence.
- expected effect on returnability:
  - candidate V4 and all earlier objects remain exactly recoverable;
  - each new rule has a direct positive or authority-preserving negative replay;
  - no stable installation, protocol derivation, integration, or public status
    change is coupled to this repair.

## Validation state

- positive validation links:
  - author-side 8/8 acceptance, 72/72 candidate, and 98/98 repository checks;
- contradictory validation links:
  - none at implementation time;
- current acceptance state: author-side repair complete; local gate, exact
  freeze, and five-lens independent targeted revalidation required.
