# Validation: Grc Integration Mechanism Risk

**Agent:** Mechanism Design Critic
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate parent mechanism-risk coherence after the child refinement result.
**Depends on:** `proposal-grc-protocol-activity-representation-child-refinement-integration-qingxu.md`

## Purpose

Validate whether the child refinement resolves the parent mechanism-risk blocker
well enough to reconnect the parent basin to an implementation-ready state.

This matters because the parent validation was mixed for a specific reason:
dynamic activity representation can improve returnability, but it can also turn
activity, mass, budget, weight, graph centrality, closure count, or topology
growth into social proof, merit, authority, or optimization pressure.

The integration is acceptable only if the child refinement converts that risk
into explicit implementation gates rather than simply moving the same ambiguity
into a richer LGRC vocabulary.

## VALIDATION

- what was checked:
  - the parent proposal and original mechanism-risk validation for the GRC/LGRC
    protocol-activity representation experiment.
  - the parent validation synthesis that marked the basin mixed-positive and
    required refinement before implementation.
  - the child refinement proposal for the LGRC-style mapping design.
  - the child mechanism-risk validation and child interpretation.
  - whether the integration proposal correctly limits the next move to
    child-side implementation of a bounded read-only sidecar.
- how it was checked:
  - compared the child refinement against the original parent mechanism-design
    blockers:
    - activity-as-merit;
    - metric-derived ranking;
    - authority drift away from `graph.json`, markdown interpretation, and
      v0.3 CLI surfaces;
    - pruning or hiding quiet, null, low-weight, or low-activity branches.
  - checked whether the child design requires source backlinks, authority notes,
    phenomenological rationale, diagnostic-only budget and weight hints,
    negative controls, and explicit stop conditions.
  - pressure-tested likely misuse patterns:
    - "higher activity means better";
    - "follow the strongest mass";
    - "closed means solved";
    - "inactive means irrelevant";
    - "LGRC telemetry is more objective than interpretation."
- observed effect on coherence:
  - positive with constraints.
  - the child refinement resolves the parent mechanism blocker at the design
    level because it keeps the dynamic layer read-only, source-backed, and
    subordinate to existing protocol authority surfaces.
  - the required `authority_note` and `phenomenology_rationale` fields are
    meaningful anti-drift controls: every event must say what source authorizes
    it and why its activity role is interpreted that way.
  - the negative controls are essential coherence guards because they force the
    implementation to show that graph activity is not automatically
    reinforcement and closure is not automatically healthy commitment.
  - coherence would fail if the implementation introduces aggregate scores,
    "best branch" labels, leaderboards, automatic routing, centrality-based
    priority, or cross-basin merit comparison.
- observed effect on returnability:
  - positive, conditional.
  - the child refinement gives a coherent returnability task: explain how the
    current state became current, especially repair paths, unresolved pressures,
    inactive retained branches, and near-closures that present-state v0.3
    surfaces do not expose by themselves.
  - it should not replace `show-budget` as the first-pass answer to where
    attention currently sits.
  - it can improve re-entry only if the sidecar reduces reconstruction effort
    without requiring the reader to inspect the sidecar plus all original
    artifacts anyway.
- observed fit or mismatch:
  - fit:
    - the integration proposal correctly treats the child basin as the resolving
      refinement for the parent mixed state.
    - the next move is correctly placed in the child basin, where the schema and
      implementation gates were validated.
    - dynamic quantities remain diagnostic evidence only, not truth, reward,
      consensus, or authority.
    - low-activity, null, or inactive branches are explicitly protected from
      disappearance.
  - residual mismatch risk:
    - branch-ordering language can still be misread as ranking if the
      implementation derives it mechanically from activity, mass, recency, or
      centrality.
    - LGRC-style telemetry may look objective enough that later agents trust it
      over markdown interpretation unless the output keeps authority labels
      visible.
    - maintenance cost remains unproven until a real sidecar is compared against
      the existing v0.3 surfaces.
- returnability result: positive, conditional
- validation polarity: positive
- verdict:
  - the child refinement resolves the parent mechanism-risk blockers enough for
    the parent basin to move from mixed-positive-awaiting-refinement to
    implementation-ready-with-child-constraints.
  - proceed with the sidecar implementation only inside
    `refinements/2026-05-12-LGRCProtocolActivityMappingDesign`.
  - do not proceed to direct PyGRC runtime integration, graph-authority
    replacement, ranking, dashboarding, automatic work routing, or cross-basin
    comparison.
  - after implementation, run another mechanism-risk check on the actual
    sidecar output. The design passes; the produced representation still has to
    prove that it does not invite activity-as-merit behavior.

## Required parent integration constraints

- The parent state may become `implementation-ready-with-child-constraints`,
  not generally implementation-ready.
- The parent should point to the child refinement as the validated continuation
  path.
- The implementation must remain a compact, read-only sidecar.
- Every dynamic event must preserve source backlinks and visible authority
  notes.
- Budget, weight, packet, activity, centrality, topology, and closure signals
  must remain diagnostic hints only.
- Quiet, null, inactive, or low-weight branches must remain visible when they
  are semantically relevant.
- No navigation recommendation may be metric-derived without markdown
  interpretation.
- The implementation interpretation must explicitly compare maintenance cost
  and returnability gain against `graph.json`, `show-budget`, artifact weights,
  and existing interpretation artifacts.

## Consensus notes

- arguments for proceed:
  - the child refinement keeps dynamic quantities diagnostic and non-authoritative;
  - low-activity, null, and inactive branches are explicitly protected.
- arguments against proceed:
  - implementation could still drift into ranking, dashboarding, or automatic routing.
- consensus reached:
  - proceed only inside the child basin and require post-implementation mechanism-risk review.
