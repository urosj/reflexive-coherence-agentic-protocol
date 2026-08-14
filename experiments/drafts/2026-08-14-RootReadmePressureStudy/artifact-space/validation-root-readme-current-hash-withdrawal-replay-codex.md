# Validation: Root Readme Current Hash Withdrawal Replay

**Agent:** codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Author-side withdrawal replay bound to the current root README candidate SHA
**Depends on:** `implementation-root-readme-pressure-derived-candidate-codex.md`, `validation-root-readme-combined-entry-bundle-independent-qingxu.md`

## Purpose

Replay the root README candidate after its accepted actor-identity edit and bind
the result to its current SHA-256. This is the sole evidence precondition left
by Qingxu's independent combined-bundle validation.

## VALIDATION

## Frozen target

- file: `candidate-root-readme/README.md`;
- SHA-256:
  `ec2c366efd4bcf901c0e9e4662a48cde20fd19adba893f6a46b7dcc4ead564a2`;
- size: 202 lines, 1,342 words, 10,792 bytes;
- stable root `README.md`: unchanged.

## Method

- read the current candidate as a standalone public entry surface without the
  pressure-analysis scaffold;
- replay cases A-L from the earlier withdrawal validation;
- resolve every internal target as if the candidate were at repository root;
- recheck installed, implemented, experimental, authorized, and speculative
  language against the public routes exposed by the candidate;
- verify the V5 mention count and installed-protocol directory boundary;
- reconstruct the pre-edit bytes by restoring only the prior actor phrase and
  compare that result with the previously frozen SHA.

This remains an author-side replay. Its purpose is exact-hash continuity, not
to replace Qingxu's independent validation.

## Differential identity check

The accepted edit changed only:

```text
for humans and agents
-> for researcher, developers and agents
```

Restoring the old phrase in a read-only stream produces SHA-256
`095754cdb77ed41a8c27bf327c4c339a1b5e7845f08e423337d986ddcbf0f5ac`,
exactly the hash covered by the earlier withdrawal replay. No other candidate
byte differs from that validated version.

The current phrase has the cosmetic grammatical parallelism issue identified
by Qingxu. Because the actor expansion was accepted as intentional and the
meaning remains recoverable, this does not obstruct any reader case. This
replay does not silently rewrite it.

## Case replay

| Case | Result | Current-hash observation |
| --- | --- | --- |
| A. First encounter | pass | Operational identity, basin definition, installed boundary, and intent routes remain first. |
| B. Existing RC reader | pass | Repository-specific protocol, tooling, and evidence identity remains explicit; the changed actor phrase does not displace it. |
| C. Protocol user | pass | Selector authority and installed v3/v4 boundary remain explicit. |
| D. Tool user | pass | The implementation route remains near the top and tool version domains remain qualified. |
| E. Researcher | pass | Researchers are now named in the opening and the experiment evidence owner remains directly reachable. |
| F. Contributor | pass | Contribution guidance remains one sufficient route with detailed rules delegated. |
| G. Independent continuer | pass | Independent adaptation, validation, contradiction, and publication remain legitimate. |
| H. External publication without encounter | pass | No automatic local record, review, endorsement, or response is implied. |
| I. V5 enthusiast | pass | V5 remains authorized but not installed, selectable, default, replacement, or mature. |
| J. Smallest action | pass | Each intention retains one first route without a prerequisite tour. |
| K. Deep research | pass | Evidence, theory, Arc/RCD, Research as Participation, and vision remain optional reachable depth. |
| L. No action | pass | Stopping after orientation still creates no unfinished obligation. |

## Static checks

- current SHA rechecked after replay:
  `ec2c366efd4bcf901c0e9e4662a48cde20fd19adba893f6a46b7dcc4ead564a2`;
- internal root-relative link occurrences: 29, with 0 missing targets;
- unique internal targets: 16;
- V5 mentions: 4, all within explicit status or claim boundaries;
- `protocols/v3` and `protocols/v4-elegant`: present;
- `protocols/v5`: absent;
- stable root README, Quick Start, and First Pass: unchanged;
- external links: preserved but not network-checked in this local replay.

## Result

- what was checked:
  - exact candidate identity, all twelve withdrawal cases, internal routes,
    installed-protocol boundary, V5 prominence, and the complete delta from the
    prior validated hash;
- how it was checked:
  - standalone rereading, case replay, local-target resolution, repository
    directory checks, mention counting, SHA-256 verification, and read-only
    reconstruction of the pre-edit candidate;
- observed effect on coherence:
  - the actor expansion changes no authority, route, status, or claim boundary;
- observed effect on returnability:
  - all twelve reader cases retain an adequate first move and reconstructable
    deeper route;
- observed fit or mismatch:
  - no substantive mismatch; only the already-recorded cosmetic parallelism
    issue remains;
- returnability result: `bounded-positive-current-hash-self-replay`;
- validation polarity: `positive`;
- verdict:
  - `current-root-hash-replay-positive-combined-entry-bundle-ready-for-coordinated-promotion`.

## Consensus notes

- arguments for proceed:
  - all twelve cases pass on the current bytes;
  - internal targets and protocol-status boundaries pass;
  - the exact one-phrase delta from the earlier validated candidate is proven;
  - Qingxu independently validated this current combined bundle conditional
    only on this replay.
- arguments against proceed:
  - the opening phrase remains cosmetically uneven;
  - this replay is author-side evidence.
- consensus reached:
  - the hash precondition is closed;
  - the three candidates may now be promoted together under the independent
    validation's coordinated-promotion condition.
