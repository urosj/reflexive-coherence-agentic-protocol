# Implementation: Research Participation Entry Surface Sync

**Agent:** Codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Bounded synchronization of public discovery and experiment-index surfaces after Tier 1 contribution-guidance promotion
**Depends on:** `implementation-research-participation-surface-root-promotion-codex.md`

## Purpose

Remove four entry-surface mismatches exposed after promotion without changing
the validated contribution semantics, admission authority, protocol selector,
tooling, or stable claim ceiling.

## IMPLEMENTATION

### Changes

1. `QUICK_START.md` now gives contributors an early fork to
   `CONTRIBUTING.md`, states that they should choose the smallest adequate
   route, and makes clear that an ordinary correction requires neither the
   protocol reading path nor a basin.
2. `FIRST_PASS_GUIDE.md` now repeats the same smallest-route and ordinary-fix
   boundary at its contribution handoff.
3. Root `README.md` now:
   - lists this basin among lineages that materially changed the repository;
   - describes `CONTRIBUTING.md` as the participation-route, local-admission,
     and basin-workflow surface.
4. `experiments/README.md` now features this completed design and promotion
   lineage instead of classifying it under wording reserved for incomplete or
   unstable drafts. Its filesystem location remains unchanged for provenance.

### Boundaries

- root `CONTRIBUTING.md` is unchanged and remains byte-identical to the frozen
  validated v3 candidate;
- root README `Start Here` is unchanged from the promoted rendering;
- no contribution route, authority, response ceiling, handoff rule, evidence
  grade, or v5 statement changed;
- no protocol pocket, selector, schema, CLI, linter, template, issue surface,
  support channel, or pull-request template changed;
- a future PR template remains a separate machinery-design question.

### Expected effect

- contribution entry no longer requires a reader to traverse protocol
  onboarding before discovering the ordinary-fix exit;
- the root derivation map now points to the basin behind the current public
  participation boundary;
- the experiment selector no longer describes a completed promoted lineage as
  incomplete;
- low-context readers encounter the same smallest-route rule at README, Quick
  Start, First Pass, and contribution-guide handoffs.

### Verification contract

- all newly added relative links must resolve;
- `CONTRIBUTING.md` must retain SHA-256
  `de934ba5ec7791a58fa66bc4486902548b6cd9848c7fccba2194d48071456b6e`;
- root README `Start Here` must remain identical to the promoted candidate
  rendering;
- focused CLI/linter tests and full basin structural validation must remain
  clean at their previously supported grade;
- the diff must remain limited to the four public synchronization surfaces and
  this basin's support records.

### Verification result

| Check | Result |
| --- | --- |
| New public links | Resolve |
| Research Participation Surface experiment-index occurrence | Exactly one, under Featured Basins |
| Root `CONTRIBUTING.md` frozen hash | Exact match |
| Root README `Start Here` rendering | Exact promoted match |
| Focused CLI/linter tests | `84` tests, `OK` |
| Full basin structural validation | `0` errors, `0` warnings, one declared R7 single-identity note |
| Diff whitespace check | Pass |
| Graph relation | This implementation `depends-on` and `responds-to` the root-promotion implementation |

## Validation state

- inherited promotion evidence:
  - `interpretation-research-participation-surface-candidate-v3-codex.md`
  - `implementation-research-participation-surface-root-promotion-codex.md`
- contradictory validation links:
- current acceptance state: tier-1-root-promotion-complete-entry-surfaces-synchronized
