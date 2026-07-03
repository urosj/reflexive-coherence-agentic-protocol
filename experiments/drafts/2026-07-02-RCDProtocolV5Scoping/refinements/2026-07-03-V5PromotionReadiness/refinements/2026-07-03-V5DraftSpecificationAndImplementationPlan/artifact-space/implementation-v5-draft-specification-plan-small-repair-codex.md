# Implementation: V5 Draft Specification Plan Small Repair

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Small repair pass after seven-role validation of the draft v5 specification and implementation plan.
**Depends on:** `interpretation:interpretation-v5-draft-specification-plan-seven-role-synthesis-consensus-steward`, `proposal:proposal-v5-draft-specification-codex`, `proposal:proposal-v5-draft-implementation-plan-codex`

## Purpose

Record the bounded repair applied to the two proposal artifacts before replay.
This keeps the repair auditable and prevents replay from testing the pre-repair
draft by accident.

## IMPLEMENTATION

### Move

Updated:

- `proposal-v5-draft-specification-codex.md`
- `proposal-v5-draft-implementation-plan-codex.md`

No protocol directory, selector surface, final schema, UI, or template was
created.

### Repair bundle applied

Specification proposal:

- added an ordinary-language first-use box;
- added plain-language glosses for Arc, RCD, basin, `v3_full_basin`, and
  `v4_elegant_continuation`;
- repaired the default opening into one bounded question or alternatives;
- stated that the default opening consumes `ask_one`;
- added route-recording rules for `execution_route`;
- required visible action ownership before waiting or handoff;
- distinguished `human_choice_needed` from `waiting_for_human_content`;
- strengthened pressure/affected-party/cost-bearer boundaries;
- added a hard ceiling on generalizing scaffolded/guided-session evidence;
- added minimal transition table and no-downgrade tightening;
- updated acceptance state to repaired and ready for targeted replay, not
  promotion.

Implementation-plan proposal:

- added runner-card requirements for visible action ownership, one-question
  consumption, and not exposing empty YAML/triggered-field lists to first-use
  humans;
- bounded source-conversation preservation to evidence-bearing cases;
- added experiment-local selector replay path;
- added repo-specific selector diff matrix;
- aligned validation outcome vocabulary;
- added expected transition checks;
- clarified that lint/schema/tooling support is intentionally deferred unless
  replay later proves it necessary;
- updated acceptance state to repaired and ready for targeted replay, not
  implementation.

### Reasoning

All seven validation lenses accepted the draft only after small repair. The
repairs are local wording and semantics changes that remove replay blockers
without expanding the protocol surface or creating `protocols/v5`.

### Expected effect on coherence

The repaired draft now has:

- clearer first-use behavior;
- explicit route reconstructability rules;
- stronger transition and no-downgrade semantics;
- stronger authority and affected-party ceilings;
- clearer selector replay boundaries;
- consistent validation outcome vocabulary.

### Expected effect on returnability

Future replay can now depend on the repaired proposal artifacts and determine
whether they are:

```text
accepted_as_draft_spec_basis
needs_more_repair_before_review
not_ready_for_promotion
```

The human/maintainer review gate remains unsatisfied.

## Validation state

- positive validation links:
  - `interpretation-v5-draft-specification-plan-seven-role-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: repaired_after_seven_role_validation; ready for
  targeted replay; not promotion-ready
