# Validation: V5 Packet Boundary Examples Role Subset

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Subset-role validation of refusal, redirect, and hidden-context examples
**Depends on:** `implementation-v5-packet-boundary-examples-codex.md`

## Purpose

Check whether the boundary examples clarify runner behavior without adding
protocol weight or weakening the packet invariants.

## VALIDATION

Selected roles:

- `conversation-ux`
- `field-sociologist`
- `invariant-math`
- `minimum-agent-runner`

### conversation-ux

Result: positive.

The examples are phrased as actions the runner can take in the moment. They do
not make the human complete fields, and they avoid turning refusal or hidden
context into another request loop. The redirect example is especially useful
because it shows that `v5` can step down when the human changes the task.

Concern: if integrated later, the examples should stay below the main guide
card so they do not become the first surface.

### field-sociologist

Result: positive.

The refusal and hidden-context examples protect agency and source integrity.
They also reduce the risk that a runner uses social pressure, memory claims,
or implied shared knowledge to continue without consent or evidence.

Concern: the redirect example should preserve who requested the redirect if
authority is contested. That is already a triggered-field concern, not a new
global record field.

### invariant-math

Result: positive.

Each example preserves the accepted record floor:

- `mode`
- `claim_ceiling`
- `state_summary`
- `next_allowed_action`

The route and action pairings are coherent:

- refusal maps to `execution_route: closed` and
  `next_allowed_action: closed`;
- redirect maps to small continuation under a redirected scope;
- hidden context maps to parked preservation.

Concern: hidden context uses `source_needed` as a triggered helper field. This
is acceptable because it is not global and appears only when source absence is
the blocker.

### minimum-agent-runner

Result: positive.

The examples are runnable by a low-context agent. Each gives a plain human
input, a short response, a record, and an explicit rule demonstrated.

Concern: no required repair. If later compressed into a one-page card, only
the response patterns should be retained.

## Result

Accepted as optional packet hardening.

No repair is required before these examples can be used as experiment-local
runner reference.

- what was checked:
  - refusal example
  - redirect example
  - hidden-context example
  - record-floor preservation
  - route and `next_allowed_action` pairings
- how it was checked:
  - subset-role review by conversation-ux, field-sociologist,
    invariant-math, and minimum-agent-runner lenses
- observed effect on coherence:
  - positive: the examples clarify boundary behavior without adding a new
    route or global field
- observed effect on returnability:
  - positive: each example leaves a minimal record a later runner can obey
- observed fit or mismatch:
  - fit: accepted packet invariants are preserved
- returnability result: positive
- validation polarity: positive
- verdict:
  - accepted as optional experiment-local packet hardening

## Validation state

- positive validation links:
- contradictory validation links:
- current acceptance state: accepted as optional hardening by selected role
  subset
