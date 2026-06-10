# Proposal: Grc Protocol Activity Representation Child Refinement Integration

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Proposed for validation
**Aspect:** Proposal
**Scope:** Integrate the validated child refinement back into the parent GRC protocol-activity representation experiment.
**Depends on:** `proposal:proposal-grc-protocol-activity-representation-test-qingxu`, `interpretation:interpretation-grc-protocol-activity-representation-validation-synthesis-qingxu`

## Purpose

This proposal asks whether the parent basin can move from "mixed-positive; refinement required" to "coherent implementation-ready" after the child refinement validated a bounded LGRC-style sidecar design.

## PROPOSAL

- proposed continuation:
  - accept `refinements/2026-05-12-LGRCProtocolActivityMappingDesign` as the resolving refinement for the parent validation blockers;
  - update the parent direction from mixed-positive-awaiting-refinement to implementation-ready-with-constraints;
  - make the next parent move an implementation in the child refinement basin, not a direct parent-level implementation;
  - keep the parent open until that sidecar implementation and its comparison interpretation are complete.
- why this over alternatives:
  - simply adding another parent interpretation would summarize the state, but would not test whether the child refinement actually resolves the original mixed signals;
  - starting a new design proposal would duplicate the child refinement, which already produced a validated mapping schema, comparison rubric, negative controls, and stop conditions;
  - a parent validation round is the smallest coherent move that reconnects the child result to the parent claim.
- expected effect on coherence:
  - turns the child basin from a side branch into the validated continuation path for the parent experiment;
  - preserves the original parent boundary that PyGRC/GRC/LGRC representation is still unproven until implementation;
  - prevents the parent from remaining semantically stale while the child has already resolved the design blocker.
- expected effect on returnability:
  - a later agent can enter the parent basin and see why the current next move is child-side implementation rather than another round of abstract debate;
  - the parent fingerprint can point to the validated child direction without requiring the reader to inspect all child validation artifacts first.
- likely validation questions:
  - Did the child refinement actually resolve the parent blockers, or only move them into a more detailed vocabulary?
  - Is another implementation still blocked by unresolved semantics, authority boundaries, mechanism risk, or organizational value concerns?
  - Is the correct next move child-side implementation, another refinement, or abandonment?

## Child result being integrated

The child refinement concluded that implementation may proceed only as a compact, read-only LGRC-style causal-history sidecar for `experiments/2026-04-15-V03DomainFitBudgetProbe`.

The child result explicitly preserves these constraints:

- `graph.json`, markdown artifacts, and v0.3 CLI budget/weight surfaces remain authoritative.
- LGRC9V3 is accepted as causal-history vocabulary and replay structure, not as a runtime equivalence claim.
- GRC9V3 remains a synchronous baseline and terminology guardrail.
- Direct PyGRC runtime integration remains deferred.
- Dynamic quantities are diagnostic evidence only, not truth, merit, reward, consensus, or cross-basin ranking.
- Every event must have source backlinks, an `authority_note`, and a `phenomenology_rationale`.
- The sidecar must include negative controls and compare itself against existing v0.3 surfaces.

## Proposed parent state after validation

If this integration proposal passes, the parent basin should record:

- current acceptance state: `implementation-ready-with-child-constraints`;
- next move: implement the sidecar in `refinements/2026-05-12-LGRCProtocolActivityMappingDesign`;
- remaining unproven claim: whether the implemented sidecar actually improves returnability over the current v0.3 surfaces.

## Validation state

- implementation links:
- positive validation links:
- `validation-grc-integration-protocol-fit-protocol-engineer.md`
- `validation-grc-integration-grc-lgrc-fit-grc-lgrc-reader.md`
- `validation-grc-integration-phenomenology-fit-phenomenology-reader.md`
- `validation-grc-integration-returnability-fit-ux-returnability-reviewer.md`
- `validation-grc-integration-mechanism-risk-mechanism-design-critic.md`
- `validation-grc-integration-organizational-value-business-organizational-value-reviewer.md`
- `interpretation-grc-protocol-activity-representation-integration-synthesis-qingxu.md`
- contradictory validation links:
- current acceptance state: implementation-ready-with-child-constraints
