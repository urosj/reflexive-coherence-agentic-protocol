# Validation: V5 Promotion Readiness Gates

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Route/action invariants, record-floor stability, and outcome semantics.
**Depends on:** `proposal-v5-promotion-readiness-gates-codex.md`

## Purpose

Check whether the gates preserve the accepted compact-runtime invariants before
any protocol promotion decision.

## VALIDATION

- what was checked:
  - one-active-route and closed-enum assumptions
  - `next_allowed_action` transition safety
  - record-floor stability under replay
  - distinction between Arc/RCD attention axes and v3/v4 protocol execution pockets
- how it was checked:
  - independent invariant review of the readiness-gates proposal against the compact-runtime findings
- observed effect on coherence:
  - Gate A correctly blocks category blur by naming v5 as a placement/routing layer
  - Gates C, D, and F correctly preserve the current evidence ceiling
  - Gate E correctly requires repository integration before any protocol move
- observed effect on returnability:
  - returnability improves because promotion cannot happen while invariants are implicit
  - returnability remains incomplete because the gate set does not yet require a canonical transition matrix
- observed fit or mismatch:
  - fit: the current recommendation to avoid `protocols/v5` is correct
  - mismatch: route/action invariants are under-specified as promotion criteria
  - mismatch: `ready_for_protocols_v5_draft` could be overread unless its filesystem and selector effects are bounded
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept the gates as a scaffold
  - add an explicit invariant gate or strengthen Gate B and Gate D before promotion can be authorized
  - clarify Arc/RCD foregrounding separately from routing into v3/v4 or a dedicated design basin
