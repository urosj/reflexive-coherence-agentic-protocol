# Proposal: Sidecar Protocol Enhancement Validation

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Validate whether copied sidecar tooling is protocol-enhancing when applied to `experiments/2026-04-15-V03DomainFitBudgetProbe` as a second complex example.
**Depends on:** `artifact-sidecar-domain-fit-budget-probe-returnability.md`, `artifact-sidecar-prototype-lint-output.md`

## Purpose

Test the claim that sidecar replay is a protocol enhancement rather than an attractive duplicate summary surface.

The target basin already has strong v0.3 surfaces: README, `show-budget`, normalized artifact weights, root synthesis, child basin records, and Smith's operator-usability validation. This makes it a harder second example than the basin where the sidecar tools were developed.

## PROPOSAL

Treat the filled sidecar replay for `experiments/2026-04-15-V03DomainFitBudgetProbe` as evidence that copied sidecar tooling is locally protocol-enhancing and should receive validation.

The proposed claim is narrow:

- the sidecar scaffold helps an operator produce a source-backed causal replay without hand-inventing structure;
- the sidecar linter catches or prevents known misuse classes: unsourced replay, authority confusion, ranking drift, budget/weight overclaiming, and PyGRC-runtime overclaiming;
- the second example adds returnability value by connecting root proposal, v0.3 activation repair, three domain branches, Smith's `show-budget` validation, root synthesis, and the stop condition in one replay surface;
- the sidecar does not replace `show-budget`, `graph.json`, artifact weights, interpretation artifacts, or live protocol validation.

The evidence currently available is:

- `artifact-sidecar-domain-fit-budget-probe-returnability.md`: a filled sidecar replay against the v0.3 domain-fit budget probe.
- `artifact-sidecar-prototype-lint-output.md`: copied sidecar linter result, reporting `No findings`.
- the earlier bootstrapping sidecar in `../../drafts/2026-05-12-GRCProtocolActivityRepresentation/refinements/2026-05-12-SidecarScaffoldAndLintTooling`, where the same linter exposed a real wording weakness before acceptance.

## Why This Is Not Just Another Summary

A summary primarily compresses content. This sidecar records a replay grammar:

- each event has source backlinks;
- each event separates structural authority from replay interpretation;
- each event states how budget and weight traces may be read;
- each event explicitly blocks ranking, reward, dashboard, and runtime-output misreadings.

For the domain-fit probe, the sidecar's distinctive contribution is not the verdict itself. The contribution is making the investigation path visible: why `show-budget` directs navigation, why the research branch exposed repair gaps, why the negotiation branch tested smoothness after repairs, and why the final state should not automatically expand into another domain.

## Boundaries

This proposal does not claim:

- live protocol-tool adoption;
- automatic graph dynamics;
- PyGRC or LGRC runtime execution;
- replacement of basin markdown, graph, budget, weight, validation, or interpretation surfaces;
- proof that every basin needs a sidecar.

The sidecar should remain optional unless validation shows that it materially improves returnability for complex or long-lived basins.

## Requested Validation

Use validators that can pressure different failure modes:

- protocol-coherence validator: checks whether the sidecar preserves basin authority instead of adding a competing semantic layer.
- returnability/UX validator: checks whether the sidecar materially reduces re-entry cost compared with README plus `show-budget`.
- mechanism-design validator: checks whether budget/weight language avoids score, rank, reward, and popularity drift.
- tooling validator: checks whether scaffold and linter behavior are specific enough to prevent common misuse without freezing exploratory work.
- GRC/LGRC boundary validator: checks whether role language remains manual replay vocabulary rather than runtime or phenomenology overclaim.

## Expected Acceptance Criteria

The proposal passes only if validators agree that the sidecar adds a distinct returnability or coordination surface that existing v0.3 tools do not already provide.

The proposal should fail or be narrowed if validators find that the sidecar mostly duplicates README/interpretion content, encourages authority confusion, or creates a new maintenance burden without enough retrieval value.

## Validation state

- implementation links:
- positive validation links:
  - `validation-sidecar-protocol-enhancement-protocol-coherence-critic.md`
  - `validation-sidecar-protocol-enhancement-returnability-ux-reviewer.md`
  - `validation-sidecar-protocol-enhancement-mechanism-design-critic.md`
  - `validation-sidecar-protocol-enhancement-tooling-implementation-engineer.md`
  - `validation-sidecar-protocol-enhancement-grc-lgrc-boundary-reviewer.md`
- contradictory validation links:
- interpretation links:
  - `interpretation-sidecar-protocol-enhancement-validation-synthesis-qingxu.md`
- current acceptance state: bounded-positive-after-validation
