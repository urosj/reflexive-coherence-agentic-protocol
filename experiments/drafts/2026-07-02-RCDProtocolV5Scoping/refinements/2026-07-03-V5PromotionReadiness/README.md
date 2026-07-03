# V5 Promotion Readiness

Refinement basin for deciding what must be true before the experiment-local
`v5` packet can become `protocols/v5`.

## Purpose

This basin separates readiness review from promotion. The parent scoping basin
has an accepted packet and bounded hardening, but it still has weaker evidence
and no live-use proof. This basin asks whether that is enough, what is missing,
and what gate must pass before creating protocol files.

## Local stance

- this basin uses graph-authoritative local structure via `artifact-space/graph.json`
- this basin keeps markdown as the semantic layer
- this basin does not create `protocols/v5`
- readiness must be explicit, not inferred from momentum
- promotion, if accepted later, should be a separate implementation move

## Entry order

1. `basin-fingerprint.json`
2. `bootstrap-a1.md`
3. `artifact-space/index.md`
4. `artifact-space/graph.json`
5. `artifact-space/proposal-v5-promotion-readiness-gates-codex.md`

## Parent Inputs

- `../../artifact-space/interpretation-v5-experiment-packet-parent-incorporation-codex.md`
- `../../artifact-space/interpretation-v5-packet-hardening-parent-incorporation-codex.md`
- `../2026-07-03-V5ExperimentProtocolPacket/artifact-space/proposal-v5-experiment-protocol-packet-codex.md`

## Current Local State

- `artifact-space/proposal-v5-promotion-readiness-gates-codex.md`
  - proposes readiness gates before `protocols/v5`
  - says current state is promotion-candidate, not promotion-ready
  - defines outcomes: `not_ready`, `draftable_but_not_promotable`, and
    `ready_for_protocols_v5_draft`
  - recommends validating the gates before any protocol creation
- seven role validations now exist for the readiness-gates proposal:
  - basin-engineer
  - conversation-ux
  - invariant-math
  - field-sociologist
  - operating-viability
  - learning-facilitator
  - minimum-agent-runner
- `artifact-space/interpretation-v5-promotion-readiness-gates-seven-role-evaluation-consensus-steward.md`
  - accepts the gates as the right review surface to repair
  - does not accept them as a final promotion decision instrument
  - records the current state as `draftable_but_not_promotable` at most
  - keeps `protocols/v5` creation blocked
- repaired readiness-gates proposal:
  - adds pass/fail thresholds
  - adds first-action and learnability criteria
  - adds transition and record-floor invariant criteria
  - adds public-evidence and institutional-claim ceilings
  - adds repository rollout and selector-entry criteria
  - keeps promotion as a separate implementation decision
- `artifact-space/interpretation-v5-promotion-readiness-gates-repair-recheck-synthesis-consensus-steward.md`
  - records positive targeted rechecks from invariant-math,
    conversation-ux, learning-facilitator, field-sociologist, and
    operating-viability
  - accepts the repaired gates as readiness criteria
  - says promotion evidence is still absent
  - keeps `protocols/v5` creation blocked

## Open Questions

1. What should an experiment-local promotion plan or promotion-candidate draft
   contain when scoped against the accepted gates?
2. Which evidence items can be replayed in the experiment area before any
   protocol creation?
3. What human or maintainer review would be required before promotion?

## Next Recorded Move

Create an experiment-local promotion plan or promotion-candidate draft against
the accepted readiness gates. Do not create `protocols/v5` yet.
