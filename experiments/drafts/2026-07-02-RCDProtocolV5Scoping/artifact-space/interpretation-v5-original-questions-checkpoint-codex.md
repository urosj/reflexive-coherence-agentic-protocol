# Interpretation: V5 Original Questions Checkpoint

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Checkpoint separating guided-usability hardening from the original v5 protocol-shape questions
**Depends on:** `interpretation-rcd-v5-scoping-decision-codex.md`, `implementation-v5-placement-routing-execution-map-codex.md`, `interpretation-v5-low-context-guide-replay-synthesis-consensus-steward.md`

## Purpose

Consolidate the current basin state before proposing the first minimal `v5`
protocol pocket. This checkpoint does not answer the protocol-shape questions
by itself. It records that the basin has enough usability evidence to stop
treating local replay hardening as the default main line.

## Interpretation

### 1. What Changed

The basin has spent several iterations validating the adoption-friction side
of the candidate `v5` direction:

- the root placement/routing map distinguishes Arc, RCD, candidate `v5`, and
  `v3`/`v4`;
- the lightweight runner contract has seven-role bounded mixed-positive
  validation;
- the `next_allowed_action` enum has seven-role bounded mixed-positive
  validation;
- the minimal record floors have seven-role bounded mixed-positive validation;
- record-floor replay over the compact-runtime cases found no new global field
  requirement;
- the compact runner guide prototype has seven-role bounded mixed-positive
  validation;
- low-context replay succeeded for `ask_one`, `preserve_only`, and
  `escalate`.

This work answered one original concern well:

```text
v5 must be light enough to enter, conversational enough to use, and explicit
enough to preserve refusal, redirect, handoff, claim ceiling, and escalation.
```

It did not yet answer the larger protocol-shape question.

### 2. What This Means

The detail refinements should now be treated as evidence, not as the main
direction.

The main unanswered questions are:

1. What is `v5` as a protocol pocket?
2. How do RCD and Arc combine into its core shape?
3. What does `v5` do that `v3`/`v4` do not?
4. What is its minimum artifact set?
5. When does it route to Arc, RCD, `v3`, `v4`, or quick guidance?
6. What is the first usable protocol draft?

Those questions should not be settled by interpretation alone. They require:

- a direct proposal;
- role validations;
- synthesis after validation.

The enum-coverage replay for `continue_light`, `handoff_only`, and `closed`
remains useful hardening, but it is no longer the next main-line move unless a
validator finds that the protocol-pocket proposal depends on it.

### 3. What This Does Not Prove

This checkpoint does not prove:

- that `v5` should be promoted;
- that the compact runner guide is final;
- that the minimal record floors are final schema;
- that Arc and RCD have been successfully combined in a protocol pocket;
- that the proposed pocket will be usable by weak agents or humans in live
  settings;
- that selector guidance should change.

It only moves the basin back from local hardening to the original design
question.

### 4. Next Likely Move

Create and validate this direct proposal.

```text
proposal-v5-minimal-protocol-pocket-codex.md
```

The proposal should answer the six protocol-shape questions explicitly and
then be validated through the established seven role lenses before any
interpretive acceptance.
