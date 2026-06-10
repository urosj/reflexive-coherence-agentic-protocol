# Validation: Grc Integration Grc Lgrc Fit

**Agent:** GRC LGRC Reader
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate parent GRC/LGRC coherence after the child refinement result.
**Depends on:** `proposal-grc-protocol-activity-representation-child-refinement-integration-qingxu.md`

## Purpose

This validation checks whether the child refinement resolves the parent
GRC/LGRC mixed state enough to make the next move implementation-ready.

It matters now because the parent basin should not remain in an abstract
mixed-positive state if the child basin has already converted the original
GRC/LGRC concern into a concrete implementation boundary. At the same time,
the parent must not overclaim: the child result authorizes a read-only
LGRC-style sidecar, not direct PyGRC runtime integration.

## VALIDATION

- what was checked:
  - the parent integration proposal,
    `proposal-grc-protocol-activity-representation-child-refinement-integration-qingxu.md`;
  - the original parent GRC/LGRC validation,
    `validation-grc-protocol-activity-representation-grc-lgrc-fit-grc-lgrc-reader.md`;
  - the child proposal,
    `refinements/2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/proposal-lgrc-protocol-activity-mapping-design-qingxu.md`;
  - the child GRC/LGRC validation,
    `refinements/2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/validation-lgrc-mapping-design-grc-lgrc-fit-grc-lgrc-reader.md`;
  - the child validation synthesis,
    `refinements/2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/interpretation-lgrc-mapping-design-validation-synthesis-qingxu.md`;
  - the PyGRC LGRC9V3 causal-history reference boundary.
- how it was checked:
  - compared the parent integration claim against the original GRC/LGRC
    blocker: the need for explicit lowering metadata rather than direct
    equivalence between protocol artifacts and PyGRC runtime entities;
  - checked whether the child refinement supplies the missing fields,
    authority boundaries, comparison rubric, negative controls, and stop
    conditions requested by the parent GRC/LGRC validation;
  - checked whether the proposal preserves the PyGRC distinction between
    LGRC9V3 causal-history/queue evidence, GRC9V3 synchronous baseline
    vocabulary, and protocol markdown/graph/budget authority.
- observed effect on coherence:
  - positive.
  - The child refinement resolves the main parent GRC/LGRC coherence risk by
    replacing loose mapping language with an explicit read-only sidecar
    schema: events are source-backed protocol activity records with
    diagnostic hints, not PyGRC cells, packet budgets, flux routes, collapse
    events, or identity-acceptance events.
  - The parent integration proposal also preserves the right containment:
    implementation should happen in the child refinement basin while the
    parent records the child as the validated continuation path.
- observed effect on returnability:
  - positive-with-constraint.
  - The proposed parent state is more returnable than leaving the parent at
    "mixed-positive; awaiting refinement" because a later agent can see that
    the specific GRC/LGRC blocker was refined and validated.
  - Returnability improvement from the dynamic representation itself is still
    unproven. That proof belongs to the sidecar implementation and comparison
    against `graph.json`, `show-budget`, artifact weights, and interpretation
    artifacts.
- observed fit or mismatch:
  - fit:
    - LGRC9V3 remains the correct first vocabulary for the sidecar because the
      needed question is causal-history oriented: how did this protocol state
      become current?
    - GRC9V3 remains the correct synchronous baseline and terminology
      guardrail.
    - Direct PyGRC runtime integration remains correctly deferred because the
      sidecar is manually lowered protocol evidence, not executable LGRC9V3
      state.
  - remaining mismatch:
    - the parent must label the next move as "LGRC-style sidecar
      implementation", not "LGRC runtime implementation";
    - the parent must keep the remaining unproven claim visible: whether the
      sidecar actually improves returnability beyond existing v0.3 surfaces.
- returnability result: positive-with-constraint
- validation polarity: positive
- verdict:
  - The child refinement coherently resolves the parent GRC/LGRC mixed state.
    The parent should accept the child basin as the validated continuation
    path and move to implementation-ready-with-child-constraints.
  - The correct next move is child-side implementation of a bounded,
    read-only LGRC-style causal-history sidecar for
    `experiments/2026-04-15-V03DomainFitBudgetProbe`.
  - Direct PyGRC runtime integration should remain deferred until the sidecar
    exists, is interpreted, and separately shows returnability value without
    confusing protocol artifacts with PyGRC runtime entities.

## Consensus notes

- arguments for proceed:
  - LGRC9V3-style causal history is now constrained as vocabulary and replay evidence, not runtime equivalence;
  - the child refinement supplied the missing lowering boundary.
- arguments against proceed:
  - direct runtime integration remains unjustified.
- consensus reached:
  - proceed with child-side LGRC-style sidecar implementation and defer PyGRC runtime claims.
