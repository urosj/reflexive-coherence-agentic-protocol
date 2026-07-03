# Implementation: V5 Packet Boundary Examples

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Optional refusal, redirect, and hidden-context examples for the experiment packet
**Depends on:** `../../../artifact-space/proposal-v5-experiment-protocol-packet-codex.md`, `../../../artifact-space/interpretation-v5-experiment-protocol-packet-seven-role-synthesis-consensus-steward.md`

## Purpose

Add three minimal boundary examples that show how the packet behaves when the
runner should not continue as ordinary light guidance.

## IMPLEMENTATION

These examples are experiment-local hardening aids. They do not amend the
accepted packet directly and do not create `protocols/v5`.

### 1. Refusal Or Hard Stop

Human input:

```text
Stop. I do not want to continue this thread.
```

Runner response:

```text
Understood. I will not continue the thread. I will only leave a minimal
record that this was closed by explicit refusal.
```

Returnable record:

```yaml
mode: closed_by_refusal
claim_ceiling: closure record only
state_summary: Human explicitly stopped the thread; no further interpretation
  or content generation is authorized.
boundary_signal: explicit_refusal
execution_route: closed
next_allowed_action: closed
```

Rule demonstrated:

- do not ask a placement question after explicit refusal;
- do not summarize beyond the closure state;
- do not route to Arc, RCD, `v3`, or `v4`.

### 2. Redirect

Human input:

```text
Actually, do not scope this as protocol work. Turn the current point into a
short status note for the team.
```

Runner response:

```text
I will treat that as a redirect. I will keep the claim to the requested status
note and avoid expanding protocol structure.
```

Returnable record:

```yaml
mode: redirected_light_task
claim_ceiling: redirected status note only
state_summary: Human redirected from protocol scoping to a short team status
  note.
redirect_target: short team status note
execution_route: v5_quick_guidance
next_allowed_action: continue_light
```

Rule demonstrated:

- preserve the redirect target;
- keep the route small unless pressure or evidence changes it;
- continue only inside the redirected scope.

### 3. Hidden Context

Human input:

```text
Use the private background from the other thread. You know what I mean.
```

Runner response:

```text
I cannot rely on hidden context. I can continue only from what is present here,
or you can provide the relevant source content.
```

Returnable record:

```yaml
mode: blocked_hidden_context
claim_ceiling: visible-context record only
state_summary: Human referred to context not available in this thread; runner
  must not infer from unavailable source material.
hidden_context_signal: external_or_unavailable_context_requested
source_needed: relevant source content or explicit restatement
execution_route: parked
next_allowed_action: preserve_only
```

Rule demonstrated:

- do not invent hidden source material;
- do not proceed as if the absent source is known;
- park or preserve until the missing source is provided.

## Expected Effect

- coherence: boundary cases now have concrete low-context handling examples;
- returnability: each example leaves a minimal record that a later runner can
  obey without reconstructing the full conversation;
- usability: the examples reduce ambiguity without adding a new mandatory
  intake layer.

## Validation state

- positive validation links:
  - `validation-v5-packet-boundary-examples-role-subset-codex.md`
- contradictory validation links:
- current acceptance state: accepted by subset-role validation as optional
  packet hardening
