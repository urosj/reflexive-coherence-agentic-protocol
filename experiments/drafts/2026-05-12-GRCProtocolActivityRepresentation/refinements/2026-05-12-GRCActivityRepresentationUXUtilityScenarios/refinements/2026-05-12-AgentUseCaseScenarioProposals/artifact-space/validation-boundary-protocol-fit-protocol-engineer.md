# Validation: Boundary Protocol Fit

**Agent:** Protocol Engineer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Protocol-authority validation of the GRC/LGRC Reader's boundary-audit use case.
**Depends on:** `proposal:proposal-lgrc-boundary-audit-grc-lgrc-reader`

## Purpose

Check whether the LGRC boundary-audit use case preserves protocol authority while giving the proposed read-only sidecar a legitimate BDD scenario.

This matters because the sidecar is most likely to drift when LGRC/PyGRC vocabulary makes reconstructed protocol activity look like runtime evidence, graph authority, semantic proof, ranking, or automatic routing. The boundary-audit scenario should make that misuse visible before implementation.

## VALIDATION

- what was checked:
  - the proposed LGRC boundary-audit use case;
  - its authority labels for replay evidence, semantic interpretation, and structural authority;
  - its source-backlink requirement for every event;
  - its rejection of runtime, ranking, routing, and activity-as-merit claims;
  - its BDD pass/fail conditions and requested negative controls.
- how it was checked:
  - compared the proposal against the current v0.3 authority model, where `graph.json` remains structural authority, `show-budget` remains budget/allocation legibility, artifact weights remain local ordering hints, and interpretation artifacts remain semantic closure;
  - checked whether the sidecar is used only as reconstructed causal-history evidence;
  - checked whether LGRC/PyGRC terms are explicitly bounded rather than imported as runtime claims;
  - checked whether the scenario would catch overclaim, false authority, automatic-routing drift, and activity-as-merit drift.
- observed effect on coherence:
  - positive. The scenario strengthens coherence by requiring each dynamic event to state what it is allowed to prove and what it is not allowed to prove.
  - It protects the parent experiment from a subtle protocol failure: replacing disciplined v0.3 surfaces with a more expressive graph narrative that appears authoritative because it uses LGRC terminology.
  - The required graph-active non-reinforcement and closure-like-but-unhealthy controls are especially important because they prevent graph activity from being read as coherence or successful closure by default.
- observed effect on returnability:
  - positive with constraints. The scenario can improve returnability for technical reviewers by letting them audit why a replay path exists without rereading every source artifact first.
  - The returnability gain only holds if the sidecar remains compact, source-backed, and explicitly subordinate to existing protocol surfaces. If boundary checking requires more reading than the current v0.3 baseline, the scenario fails.
- observed fit or mismatch:
  - fit: this use case preserves protocol authority because it defines the sidecar as read-only replay evidence, not structural authority, semantic closure, runtime trace, or routing engine.
  - fit: it should remain separately testable because its main job is not to prove utility, but to keep utility scenarios from overclaiming.
  - fit: it complements long-gap re-entry, implementation drift recovery, and handoff scenarios by checking whether their replay outputs stay inside valid authority boundaries.
  - constraint: it should be accepted as a required safety/control BDD scenario, not merged away into the positive utility scenarios.
  - constraint: final scenario wording must keep `not_runtime_claim`, `not_ranking_signal`, and rejected-misuse fields explicit rather than implied.
- returnability result: accepted as boundary-control scenario
- validation polarity: positive-with-constraints
- consensus recommendation: accept as a required safety/control BDD scenario
- verdict:
  - The LGRC boundary-audit use case preserves protocol authority and should become an accepted safety/control BDD scenario in the concrete scenario set.
  - It should not be treated as the main positive utility case, because its value is to guard the other scenarios against overclaim.
  - It should not be merged away, because the protocol needs a separately visible test that LGRC-style replay remains non-authoritative, non-runtime, non-ranking, and source-backed.
  - Acceptance constraints: every event must backlink to protocol evidence; LGRC/PyGRC vocabulary must carry explicit authority labels; graph activity must not imply reinforcement or healthy closure; the sidecar must fail this scenario if it reads like a runtime trace, ranking dashboard, automatic route, or replacement for v0.3 authority surfaces.
