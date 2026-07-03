# Validation: V5 Minimal Protocol Pocket

**Agent:** basin-engineer
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Basin architecture validation of the minimal v5 protocol pocket proposal
**Depends on:** `proposal-v5-minimal-protocol-pocket-codex.md`

## Purpose

Check whether the proposed minimal `v5` pocket has a coherent basin and
protocol architecture before it is treated as the next prototype target.

## VALIDATION

- what was checked:
  - relation between `v5`, Arc, RCD, `v3`, and `v4-elegant`
  - proposed repository artifact set
  - proposed session record
  - graph position and claim ceiling
- how it was checked:
  - architectural review against the parent placement map, record-floor replay,
    and current protocol selector roles
- observed effect on coherence:
  - positive: `v5` is clearly positioned as placement/routing/scaffolding
    rather than `v3`/`v4` replacement
  - positive: Arc and RCD are mostly treated as two axes, not phases
  - mixed: `placement` is introduced as a global record field even though
    record-floor replay did not justify a new global field
  - mixed: `placement` mixes unlike targets: Arc/RCD attention axes and
    `v3`/`v4` execution pockets
- observed effect on returnability:
  - mixed-positive: returnable as a prototype design-basin target, not as
    promoted `protocols/v5/` guidance
- observed fit or mismatch:
  - fit: the minimal artifact set avoids premature template and schema bloat
  - mismatch: routing precedence is underspecified for mixed cases where
    unclear contact, condition pressure, and contested claims co-occur
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as the right first shape to become a prototype design basin
  - do not accept as a finished minimal `v5` pocket or repository protocol
    guidance

## Required Repairs Before Acceptance

- split or clarify `foreground_axis` versus `execution_route`, or justify why
  one `placement` field can safely carry both
- reconcile `placement` with the accepted minimal record floor
- add explicit precedence rules for escalation, refusal, hidden context,
  contested claims, Arc foregrounding, RCD foregrounding, quick guidance, and
  `v4` continuation
- state the prototype design basin boundary and acceptance gates
