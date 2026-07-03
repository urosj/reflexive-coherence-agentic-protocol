# Implementation: V5 Experiment-Local Candidate Draft

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Experiment-local candidate file surfaces for a possible future
`protocols/v5` draft.
**Depends on:** 

## Purpose

Record the creation of concrete candidate `v5` protocol surfaces inside the
experiment area so the next move can test real files without creating
`protocols/v5`.

## IMPLEMENTATION

### 1. Candidate Location

The candidate protocol surfaces are in:

```text
candidate-protocol-v5/
```

This directory is experiment-local. It is not `protocols/v5`, selector
guidance, final protocol text, final schema, UI guidance, template guidance,
public-evidence machinery, or a default recommendation.

### 2. Candidate File Set

Created surfaces:

- `candidate-protocol-v5/README.md`
- `candidate-protocol-v5/runner-card.md`
- `candidate-protocol-v5/route-action-table.md`
- `candidate-protocol-v5/record-floor.md`
- `candidate-protocol-v5/boundary-examples.md`
- `candidate-protocol-v5/promotion-evidence.md`
- `candidate-protocol-v5/protocol-fingerprint.json`

These filenames intentionally match the future file inventory from the accepted
promotion plan, while the containing directory keeps them inside the experiment
ceiling.

### 3. Incorporated Requirements

The draft carries forward:

- accepted packet identity: `v5` is placement, routing, and cultivation, not a
  replacement for `v3` or `v4-elegant`;
- accepted guide card: start light, check pressure, keep taxonomy runner-side,
  choose route, record a four-field floor, obey `next_allowed_action`;
- accepted route/action enum and no-downgrade constraints;
- accepted record floor with triggered fields only;
- scaffold-history replay lessons for redirect, refusal, hard stop, re-entry,
  bare-metadata failure, handoff, and pressure behavior;
- RCD Agentic Guide fit requirements:
  - RCD route mini-card;
  - scaffolded-vs-native claim examples;
  - support debt and naturalization debt as triggered content;
  - high-stakes reflective-only boundaries;
  - facilitation-dependency warning;
  - artifact-capture correction;
  - ordinary-language entry.

### 4. Expected Effect On Coherence

The candidate files turn the accepted packet into a testable surface without
promoting it.

This should reduce ambiguity in the next replay step because replay can start
from file-level surfaces rather than from basin history.

### 5. Expected Effect On Returnability

Future runners can enter through:

```text
candidate-protocol-v5/README.md -> candidate-protocol-v5/runner-card.md
```

Then they can inspect route/action, record floor, or boundary examples only
when triggered.

### 6. Current Claim Ceiling

```text
experiment-local candidate draft; ready for validation and replay; not ready
for protocols/v5 creation
```

### 7. Next Move

Run targeted validation and replay against these files:

- selector-entry replay;
- first-session learner trace from `runner-card.md`;
- boundary behavior replay;
- pressure behavior replay;
- transition coverage replay for all `next_allowed_action` values.

## Validation state

- positive validation links:
- contradictory validation links:
- current acceptance state: implementation recorded; validation pending
