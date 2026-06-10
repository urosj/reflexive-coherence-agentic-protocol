# Validation: Ux Utility Scenarios Returnability Fit

**Agent:** UX Returnability Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether BDD-style scenarios sharpen returnability before sidecar implementation.
**Depends on:** `proposal-ux-utility-scenarios-before-sidecar-implementation-qingxu.md`

## Purpose

This validation checks whether the proposed BDD-style UX/utility scenario gate is likely to sharpen returnability before implementing the LGRC-style sidecar.

It matters now because the mapping-design refinement already made the sidecar technically coherent, but not yet operationally necessary. A sidecar that only adds a new graph surface without changing how a returning agent, coordinator, or reviewer re-enters the basin should not be implemented.

## VALIDATION

- what was checked:
  - the proposal's scenario format: Given / When / Then / Existing v0.3 baseline / New sidecar utility / Failure condition / Out-of-scope temptation;
  - the proposed scenario families: long-gap re-entry, repair recovery, missed-pressure detection, closure audit, handoff compression, and business/organizational view;
  - whether the scenarios can distinguish real sidecar utility from capabilities already provided by `graph.json`, `show-budget`, artifact weights, and interpretation artifacts.
- how it was checked:
  - compared each scenario family against the validated sidecar boundary from the mapping-design interpretation;
  - evaluated whether each family asks a concrete operator question that a later agent could test;
  - checked whether the proposal includes failure cases where the sidecar should lose to existing v0.3 surfaces;
  - looked for missing re-entry scenarios that would expose whether the sidecar improves navigation rather than adding maintenance surface.
- observed effect on coherence:
  - positive: the BDD gate forces the implementation to justify itself through user-visible behavior rather than representational elegance;
  - positive: the proposed format keeps authority boundaries explicit by requiring an existing v0.3 baseline and a failure condition for every scenario;
  - remaining risk: the proposal defines scenario families but does not yet instantiate actual scenarios, so implementation should remain paused until at least a compact scenario set is written and accepted.
- observed effect on returnability:
  - positive for long-gap re-entry, repair recovery, closure audit, and handoff compression, because these are exactly the cases where present-state surfaces can be insufficient and event order matters;
  - mixed for missed-pressure detection, because it is useful only if it preserves inactive or low-weight branches without turning them into hidden rankings;
  - mixed for business/organizational view, because it is valuable as a cost/benefit check but too broad unless tied to concrete second-agent handoff behavior;
  - strong requirement: the scenario set must include at least one test where `show-budget` is the better tool, otherwise the sidecar is being overclaimed.
- observed fit or mismatch:
  - strong fit:
    - long-gap re-entry: "How did this state become current?" is the sidecar's clearest returnability use.
    - repair recovery: bug/drift/process repair chains are hard to reconstruct from present budget state alone.
    - closure audit: the sidecar can expose whether closure followed adequate pressure or skipped unresolved branches.
    - handoff compression: a compact causal trace could reduce arbitrary file-hopping for a second agent.
  - weak or needs tightening:
    - missed-pressure detection: must distinguish "low activity but important" from "inactive because rejected" without creating a priority metric.
    - business/organizational view: should not remain a generic value claim; it needs a concrete scenario such as "new coordinator regains context in fewer reads without losing rejected-path rationale."
  - missing or should be explicit:
    - a "sidecar loses" scenario where the actor only needs present allocation and should use `show-budget`;
    - a "false confidence" scenario where a neat dynamic trace would mislead unless source backlinks and interpretation are checked;
    - a "maintenance burden" scenario where the sidecar is rejected because producing it costs more than the re-entry benefit;
    - a "second-agent disagreement" scenario where another agent follows the sidecar trace and challenges whether it preserved the right pressure.
 - returnability result: mixed-positive
 - validation polarity: mixed-positive
- verdict:
  - The BDD-style scenario gate should proceed and should block sidecar implementation until concrete scenarios are written. It is the right refinement because it tests whether the sidecar enables new operator behavior rather than merely encoding the same basin in a more elaborate graph form.
  - Implementation should be allowed only if the scenario set contains a small core of passing scenarios and at least one explicit losing scenario where existing v0.3 surfaces are better. If the scenarios cannot show reduced file-hopping, better repair/closure reconstruction, or safer handoff for a later agent, the sidecar should be deferred or abandoned.

## Consensus notes

- arguments for proceed:
  - long-gap re-entry, repair recovery, closure audit, and handoff compression are concrete returnability tests;
  - explicit v0.3 baseline comparison prevents overclaiming.
- arguments against proceed:
  - missed-pressure and business scenarios need tightening to avoid broad value claims.
- consensus reached:
  - proceed to a compact scenario artifact with explicit sidecar-loses controls.
