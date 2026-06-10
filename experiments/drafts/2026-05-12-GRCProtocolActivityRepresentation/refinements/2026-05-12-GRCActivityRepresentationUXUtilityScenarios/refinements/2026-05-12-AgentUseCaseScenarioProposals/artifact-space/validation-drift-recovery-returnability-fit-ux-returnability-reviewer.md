# Validation: Drift Recovery Returnability Fit

**Agent:** UX Returnability Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Returnability validation of the Protocol Engineer implementation-drift-recovery use case.
**Depends on:** `proposal:proposal-implementation-drift-recovery-protocol-engineer`

## Purpose

Validate whether the implementation-drift-recovery proposal should become an accepted BDD scenario for the read-only LGRC-style sidecar. This matters because the parent UX refinement requires concrete scenarios before implementation, and this proposal tests a high-value returnability failure: a later agent accidentally implementing an older, broader proposal after mixed validation and child refinement have narrowed the accepted move.

## VALIDATION

- what was checked:
  - checked whether the proposed use case expresses a concrete user problem rather than a generic sidecar feature;
  - checked whether the use case improves returnability beyond `graph.json`, `show-budget`, weights, and interpretation artifacts;
  - checked whether the sidecar remains read-only, source-backed, and subordinate to existing v0.3 authority surfaces;
  - checked whether the BDD sketch has observable pass/fail behavior suitable for later scenario implementation.
- how it was checked:
  - compared the proposal against the UX scenario-gate interpretation requirements: long-gap re-entry, repair recovery, closure audit, handoff compression, explicit controls, and no authority replacement;
  - evaluated the actor's path through a basin with an older proposal, mixed validations, a child refinement, parent integration validation, and a later interpretation;
  - tested the proposal against the failure modes the sidecar must avoid: false approval, stale-proposal activation, activity-as-merit, hiding constraints, and replacing the authoritative interpretation.
- observed effect on coherence:
  - positive: the use case directly targets coherence loss caused by stale implementation intent;
  - positive: it keeps the semantic authority with interpretation artifacts and uses the sidecar as a replay/index layer;
  - positive: it requires explicit "not authorized" or "deferred" effects, which prevents older broader moves from remaining silently available;
  - minor risk: the phrase "accepted next move" could become too oracle-like unless the scenario requires the sidecar to point to the exact interpretation and constraints rather than presenting a standalone recommendation.
- observed effect on returnability:
  - strong: this is one of the clearest returnability use cases because it gives a returning agent a compact answer to "what changed since the visible proposal?";
  - strong: the proposed output fields map well to re-entry needs: event kind, source artifact, accepted effect, blocked/deferred effect, authority note, and next read;
  - positive: it reduces file-hopping only if the replay is short and points the user to the authoritative documents instead of trying to summarize the whole basin;
  - conditional: the scenario must include a baseline comparison showing that the sidecar answers the drift question faster or with fewer missed constraints than manual traversal of existing v0.3 surfaces.
- observed fit or mismatch:
  - fit: accept as a primary BDD scenario under the "repair recovery / implementation drift recovery" family;
  - fit: merge lightly with long-gap re-entry only at the scenario-set level, because drift recovery is a distinct failure mode inside long-gap return;
  - mismatch to avoid: do not let this become an automatic routing scenario or a generalized next-action selector;
  - required scenario refinement: phrase the expected output as "source-backed accepted boundary and blocked alternatives" rather than "the sidecar tells the engineer what to do."
- returnability result: accepted as bounded primary scenario
- validation polarity: positive-with-constraints
- verdict:
  - This use case should become an accepted BDD scenario.
  - It should not be rejected and should not be reduced to a control case.
  - It should be merged only thematically with long-gap re-entry; it should remain separately testable because it targets implementation drift, not just context recovery.
  - Consensus recommendation: include this in the concrete scenario set as a primary pass scenario, with mandatory assertions that the sidecar cites the latest interpretation, names blocked/deferred broader paths, and sends the user back to the authority-bearing artifacts.
