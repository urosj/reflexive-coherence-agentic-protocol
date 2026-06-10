# Validation: Grc Integration Returnability Fit

**Agent:** UX Returnability Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate parent returnability coherence after the child refinement result.
**Depends on:** `proposal-grc-protocol-activity-representation-child-refinement-integration-qingxu.md`

## Purpose

This validation checks whether the child refinement result coherently resolves
the parent returnability mixed signal. It matters now because the parent basin
should not remain in a stale "mixed-positive; refinement required" state if the
child basin has already converted the returnability concern into executable
implementation constraints.

## VALIDATION

- what was checked:
  - the parent integration proposal
    `proposal-grc-protocol-activity-representation-child-refinement-integration-qingxu.md`
  - the original parent synthesis
    `interpretation-grc-protocol-activity-representation-validation-synthesis-qingxu.md`
  - the child refinement proposal
    `refinements/2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/proposal-lgrc-protocol-activity-mapping-design-qingxu.md`
  - the child returnability validation
    `refinements/2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/validation-lgrc-mapping-design-returnability-fit-ux-returnability-reviewer.md`
  - the child validation synthesis
    `refinements/2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/interpretation-lgrc-mapping-design-validation-synthesis-qingxu.md`
- how it was checked:
  - compared the original parent returnability blocker against the child
    constraints that now govern implementation
  - checked whether the child result preserves the practical division of labor:
    `show-budget` for first-pass branch ordering, and the sidecar for causal
    replay, repair recovery, and missed-pressure detection
  - checked whether implementation would still require another design
    refinement before a sidecar can be attempted
  - treated "returnability improvement" as still unproven until a concrete
    sidecar is implemented and compared against current v0.3 surfaces
- observed effect on coherence:
  - positive
  - the child refinement resolves the parent ambiguity by narrowing the dynamic
    layer to a read-only, source-backed LGRC-style causal-history sidecar
  - the integration proposal correctly keeps protocol authority with
    `graph.json`, markdown artifacts, and v0.3 budget/weight surfaces
  - the parent can coherently move from "mixed-positive; refinement required"
    to "implementation-ready-with-child-constraints" without claiming that the
    sidecar has already proven value
- observed effect on returnability:
  - mixed-positive, but no longer blocked at the design level
  - the child refinement does not overclaim: it explicitly says the sidecar is
    not a better first-entry surface than `show-budget`
  - the sidecar's justified returnability target is narrower and useful:
    reconstructing how the current state became current, especially repair
    paths, topology-changing refinements, retained inactive branches, and
    closure or near-closure risks
  - the required comparison against current v0.3 surfaces is the correct guard:
    implementation must prove that replay answers causal re-entry questions
    with bounded reading cost
- observed fit or mismatch:
  - fit:
    - the child result directly addresses the original returnability concern by
      separating present-state navigation from causal-history replay
    - the proposed event fields, `authority_note`, `phenomenology_rationale`,
      negative controls, and stop conditions are sufficient for a bounded
      implementation attempt
  - remaining mismatch:
    - implementation can still fail if the sidecar duplicates README plus
      `show-budget`, becomes a dashboard, or asks a future reader to inspect
      more surfaces instead of fewer
    - that mismatch is now an implementation-test risk, not a reason for
      another pre-implementation design refinement
- returnability result: implementation-ready with child constraints; value still
  requires sidecar comparison proof
- validation polarity: positive with implementation constraints
- verdict:
  - the child refinement coherently resolves the parent returnability mixed
    signal enough to proceed
  - the parent should accept the child basin as the resolving refinement and set
    the next move to child-side sidecar implementation
  - another parent design/refinement round is not needed before that
    implementation unless another validator identifies a blocker outside the
    returnability axis

## Consensus notes

- arguments for proceed:
  - the child refinement separates first-pass allocation reading from causal-history replay;
  - the sidecar has a concrete comparison target against existing v0.3 surfaces.
- arguments against proceed:
  - returnability value is not proven until the sidecar exists and is compared.
- consensus reached:
  - proceed to implementation, but judge success by bounded re-entry improvement over current surfaces.
