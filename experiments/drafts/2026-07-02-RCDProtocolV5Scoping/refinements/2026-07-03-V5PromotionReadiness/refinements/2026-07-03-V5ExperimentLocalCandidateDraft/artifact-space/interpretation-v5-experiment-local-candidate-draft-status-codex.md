# Interpretation: V5 Experiment Local Candidate Draft Status

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Local status interpretation for the experiment-local candidate `v5`
draft files.
**Depends on:** `implementation-v5-experiment-local-candidate-draft-codex.md`

## Purpose

Consolidate what the candidate draft basin now contains and what it enables
without treating it as promotion evidence.

## Interpretation

### 1. What changed

This basin now contains a concrete candidate protocol surface:

```text
candidate-protocol-v5/
```

Candidate files:

- `README.md`
- `runner-card.md`
- `route-action-table.md`
- `record-floor.md`
- `boundary-examples.md`
- `promotion-evidence.md`
- `protocol-fingerprint.json`

The implementation artifact records the file set and the candidate-draft claim
ceiling.

### 2. What this means

The promotion-readiness line now has exact candidate surfaces to replay.

Current local state:

```text
experiment-local candidate draft created; validation and replay pending;
protocols/v5 still uncreated
```

The draft intentionally incorporates:

- the accepted packet identity and guide card;
- closed route and `next_allowed_action` enums;
- route precedence and no-downgrade rules;
- four-field global record floor;
- triggered fields for route, source, pressure, boundary, and RCD placement;
- boundary examples for refusal, redirect, hidden context, handoff, pressure,
  high-stakes contexts, facilitation dependency, and artifact capture;
- RCD Agentic Guide carry-forward requirements, including the RCD route
  mini-card and scaffolded-vs-native claim examples;
- promotion-evidence separation.

### 3. What this does not prove

This draft does not prove:

- selector-entry behavior;
- first-session learner behavior;
- boundary behavior under replay;
- pressure robustness;
- public wording readiness;
- human or maintainer approval;
- live or externally observed guided-human evidence;
- readiness to create `protocols/v5`.

It does not update selectors and does not create any file under `protocols/v5`.

### 4. Next likely move

Run targeted validation and replay against the candidate files:

1. selector-entry replay;
2. first-session learner trace from `runner-card.md`;
3. boundary behavior replay;
4. pressure behavior replay;
5. transition coverage replay over all `next_allowed_action` values and
   invalid enum rejection.
