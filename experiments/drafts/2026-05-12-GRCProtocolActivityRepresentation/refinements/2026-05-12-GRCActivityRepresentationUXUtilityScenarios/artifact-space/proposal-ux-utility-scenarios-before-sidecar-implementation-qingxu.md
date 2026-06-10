# Proposal: Ux Utility Scenarios Before Sidecar Implementation

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Proposed for validation
**Aspect:** Proposal
**Scope:** Define BDD-style UX utility scenarios as a pre-implementation gate for the LGRC-style sidecar.
**Depends on:** Parent integration synthesis and mapping-design child interpretation; see "Prior validated state" below.

## Purpose

This proposal asks for a UX/utility refinement before implementation. The goal is to make the value claim operational: what new user or agent behavior becomes easier, safer, or more reliable with the sidecar than with the current v0.3 surfaces alone?

## Prior validated state

This refinement depends on:

- `../../artifact-space/interpretation-grc-protocol-activity-representation-integration-synthesis-qingxu.md`
- `../2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/interpretation-lgrc-mapping-design-validation-synthesis-qingxu.md`
- `../2026-05-12-LGRCProtocolActivityMappingDesign/artifact-space/proposal-lgrc-protocol-activity-mapping-design-qingxu.md`

## PROPOSAL

- proposed continuation:
  - create a UX/utility scenario set before implementing the LGRC-style sidecar;
  - express each scenario in a BDD-style form: Given / When / Then / Existing surface baseline / New sidecar utility / Failure condition;
  - use those scenarios as acceptance gates for the sidecar implementation in `2026-05-12-LGRCProtocolActivityMappingDesign`;
  - keep implementation paused until the scenario set is validated.
- why this over alternatives:
  - the current design is technically coherent but still abstract from a user-utility perspective;
  - without scenario gates, the sidecar could satisfy the schema while failing to enable anything practically new;
  - BDD-style scenarios make the implementation testable as operator behavior, not representational elegance.
- expected effect on coherence:
  - turns "improves returnability" into concrete usage claims;
  - prevents the implementation from drifting into visualization, dashboarding, ranking, or runtime integration;
  - clarifies which proposed uses are already handled well enough by v0.3 and should not justify extra surface area.
- expected effect on returnability:
  - should give a later agent a checklist of what the sidecar must help them do;
  - should make it easier to reject the sidecar if it does not reduce reconstruction effort or improve handoff clarity.
- likely validation questions:
  - Are these scenarios concrete enough to guide implementation?
  - Do they identify utility beyond the current v0.3 surfaces?
  - Do they avoid overreach into ranking, automation, authority replacement, or direct PyGRC runtime semantics?
  - Do they preserve the already validated sidecar constraints?

## Candidate scenario families

The scenario set should cover at least these families:

- long-gap re-entry: a returning agent needs to understand how the current state became current;
- repair recovery: an agent needs to find which bug, drift, or process repair changed the protocol path;
- missed-pressure detection: an agent needs to notice unresolved or low-activity branches that `show-budget` does not foreground;
- closure audit: an agent needs to distinguish healthy interpretation from premature or misleading closure;
- handoff compression: a coordinator needs to hand another agent a compact trace without requiring full-basin reread;
- business/organizational view: a reviewer needs to know whether the sidecar reduces coordination cost enough to justify maintenance.

## Proposed scenario format

Each scenario should include:

- `Scenario`: short scenario name.
- `Actor`: user, coordinator, returning agent, validator, maintainer, or organizational reviewer.
- `Given`: current basin state or source surfaces available.
- `When`: the actor's task.
- `Then`: expected useful behavior.
- `Existing v0.3 baseline`: how the actor would do this with current surfaces.
- `New sidecar utility`: what becomes easier, safer, faster, or more legible.
- `Failure condition`: what would show the sidecar did not earn its keep.
- `Out-of-scope temptation`: ranking, dashboarding, authority replacement, runtime integration, or other misuse to avoid.

## Candidate acceptance gates

Implementation should proceed only if validation accepts at least a small core set of scenarios where the sidecar has plausible utility beyond existing v0.3:

- at least one scenario where event order matters more than present budget state;
- at least one scenario where a low-activity/null branch must remain visible;
- at least one scenario where closure needs auditing rather than accepting as solved;
- at least one scenario where a second agent can reduce arbitrary file-hopping;
- at least one scenario where the sidecar should explicitly lose to `show-budget` because present-state allocation is already the better answer.

## Validation state

- implementation links:
- positive validation links:
- `validation-ux-utility-scenarios-protocol-fit-protocol-engineer.md`
- `validation-ux-utility-scenarios-returnability-fit-ux-returnability-reviewer.md`
- `validation-ux-utility-scenarios-organizational-value-business-organizational-value-reviewer.md`
- `validation-ux-utility-scenarios-mechanism-risk-mechanism-design-critic.md`
- `validation-ux-utility-scenarios-grc-lgrc-fit-grc-lgrc-reader.md`
- `validation-ux-utility-scenarios-bdd-fit-bdd-scenario-reviewer.md`
- `interpretation-ux-utility-scenarios-validation-synthesis-qingxu.md`
- contradictory validation links:
- current acceptance state: scenario-gate-accepted; concrete-scenarios-required-before-implementation
