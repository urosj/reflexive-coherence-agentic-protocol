# Validation: Ux Utility Scenarios Grc Lgrc Fit

**Agent:** GRC LGRC Reader
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether UX scenarios fit the LGRC-style causal-history sidecar boundary.
**Depends on:** `proposal-ux-utility-scenarios-before-sidecar-implementation-qingxu.md`

## Purpose

Validate whether the proposed UX/utility scenario refinement preserves the
already accepted LGRC-style causal-history sidecar boundary. This matters now
because the previous mapping-design refinement authorized only a bounded,
read-only replay surface. UX scenarios can clarify utility, but they can also
quietly pull the work toward dashboarding, ranking, routing, or direct PyGRC
runtime integration if their expected behavior is framed too strongly.

## VALIDATION

- what was checked:
  - the proposal to define BDD-style UX utility scenarios before sidecar
    implementation;
  - the candidate scenario families: long-gap re-entry, repair recovery,
    missed-pressure detection, closure audit, handoff compression, and
    business/organizational view;
  - whether those scenario families fit an LGRC9V3-style causal-history
    sidecar rather than implying live PyGRC execution or protocol authority
    replacement.
- how it was checked:
  - compared each scenario family against the prior mapping-design constraints:
    read-only sidecar, source-backed events, LGRC9V3 as replay vocabulary,
    GRC9V3 as terminology guardrail, diagnostic-only budget/weight hints, and
    no direct runtime integration;
  - separated questions that require causal event order from questions already
    answered by current v0.3 surfaces such as `show-budget`, `graph.json`,
    artifact weights, and interpretation artifacts;
  - checked whether the proposed BDD format keeps expected behavior observable
    without turning sidecar output into ranking, automation, or authority.
- observed effect on coherence:
  - positive: the proposal strengthens coherence by forcing the sidecar to earn
    its existence through concrete operator tasks rather than through abstract
    graph elegance;
  - the strongest fit is for scenarios where ordered activity matters: repair
    chains, topology-changing refinements, transition from mixed validation to
    interpreted continuation, and closure or near-closure audit;
  - the proposal remains coherent with LGRC if every `Then` clause describes
    improved replay, reconstruction, comparison, or handoff, not automatic
    decision-making.
- observed effect on returnability:
  - positive with constraints: causal-history scenarios can improve
    returnability when a later agent asks "how did this state become current?"
    or "which repair path changed the available continuation?";
  - long-gap re-entry, repair recovery, closure audit, and handoff compression
    are the best-matched families because they require event order,
    source-backed route reconstruction, and explanation of transitions;
  - present-state allocation questions should remain with v0.3 surfaces. If the
    actor asks "where is attention now?" or "which basin currently has most
    budget?", `show-budget` is still the correct first surface.
- observed fit or mismatch:
  - strong fit:
    - long-gap re-entry, when framed as causal replay from source events;
    - repair recovery, when framed as locating the event sequence that repaired
      drift or changed the path;
    - closure audit, when framed as distinguishing interpreted commitment from
      premature closure risk;
    - handoff compression, when framed as compact route reconstruction with
      links back to source artifacts.
  - conditional fit:
    - missed-pressure detection, only if it preserves inactive, low-weight, or
      null-result branches without implying that the sidecar knows their
      importance better than interpretation artifacts;
    - business/organizational view, only if it measures handoff and coordination
      value, not productivity, merit, or team performance.
  - should remain with current v0.3 surfaces:
    - present budget distribution;
    - branch ordering by current allocation;
    - structural authority checks;
    - graph membership, parent/child/refinement relations, and validation of
      conservation;
    - final semantic judgment about whether a proposal is accepted, rejected,
      or closed.
  - mismatch risk:
    - any scenario that expects the sidecar to recommend the next branch, assign
      priority, infer consensus, execute topology changes, or run PyGRC dynamics
      exceeds the validated boundary.
- returnability result: positive with constraints
- validation polarity: mixed-positive
- verdict:
  - The UX scenario refinement fits the LGRC-style causal-history sidecar
    boundary and should proceed, provided the scenario set explicitly separates
    causal replay utility from current-state v0.3 utility. The most appropriate
    implementation targets are re-entry, repair recovery, closure audit, and
    handoff compression. Present allocation, structural authority, and accepted
    semantic state should remain with existing v0.3 surfaces. Direct PyGRC
    runtime integration remains out of scope.

## Consensus notes

- arguments for proceed:
  - the strongest scenarios require causal event order, which matches the sidecar boundary;
  - the proposal distinguishes replay utility from current-state v0.3 utility.
- arguments against proceed:
  - scenarios must not imply live PyGRC execution, automatic priority, or runtime topology changes.
- consensus reached:
  - proceed with causal-history scenarios and keep direct PyGRC runtime integration out of scope.
