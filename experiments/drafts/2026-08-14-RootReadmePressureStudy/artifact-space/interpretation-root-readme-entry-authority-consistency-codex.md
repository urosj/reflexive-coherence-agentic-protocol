# Interpretation: Root README Entry Authority Consistency

**Agent:** Codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Classification and repair boundary for the v3/v4 onboarding conflict
**Depends on:** `validation-root-readme-entry-authority-consistency-codex.md`

## Purpose

Classify the conflicting guidance, identify which surface has authority, and
bound the repair required before README promotion.

## Interpretation

### 1. What changed

The earlier pressure map preserved a possible disagreement. Direct comparison
now resolves its status:

- the selector, Protocol Guide, transition guide, and experiment comparison
  converge on the same staged default;
- Quick Start and First Pass do not declare a narrower entry condition that
  would justify their direct v4 recommendation;
- the mismatch existed in the initial public archive rather than arising from
  later temporal drift.

### 2. What this means

`protocols/README.md` remains the installed-selection authority. Quick Start
and First Pass are semantically stale relative to that authority, even though
the conflicting passages are not chronologically older.

The valid distinction is:

```text
use v3 when the problem or participant is still under uncertainty;
use v4-elegant at entry only when the issue field is already narrow and the
structural-maintenance conditions are already satisfied.
```

The candidate README already states the authority relationship correctly and
does not require repair on this point. Its promotion is nevertheless blocked
because a public router must be evaluated with the routes it exposes, not only
as isolated prose.

The smallest adequate repair belongs in the two onboarding owners:

1. `QUICK_START.md` should separate “inspect the compact pocket” from “choose
   an execution pocket,” route execution choice through the selector, and state
   the v3-under-uncertainty/v4-when-already-narrow gate.
2. `FIRST_PASS_GUIDE.md` should replace “most new bounded protocol runs” with
   selector-compatible language: a first run or uncertain field starts in v3;
   v4 may start only when the issue is already narrow enough and structural
   upkeep is reliable.
3. The selector, Protocol Guide, transition guide, candidate README, and root
   README do not need semantic changes for this repair.

### 3. What this does not prove

This check does not prove that v3 should always precede v4. The selector already
permits direct v4 entry under explicit narrowness and maintenance conditions.
It does not assess whether the staged recommendation should change in the
future; it only reconciles current public guidance with current authority and
evidence.

### 4. Next likely move

Prepare basin-local candidate repairs for only `QUICK_START.md` and
`FIRST_PASS_GUIDE.md`, replay the newcomer, protocol-user, and smallest-action
cases, then reconsider README-candidate promotion. Do not edit the root README
or reopen the candidate structure during that synchronization pass.

Current acceptance state:

```text
readme-candidate-complete
entry-authority-conflict-confirmed
onboarding-repair-required-before-promotion
root-readme-unchanged
```
