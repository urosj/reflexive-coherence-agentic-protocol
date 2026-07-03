# Proposal: V5 Experiment Local Promotion Plan

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Experiment-local plan for a possible future `protocols/v5` promotion.
**Depends on:** `proposal-v5-promotion-readiness-gates-codex.md`, `interpretation-v5-promotion-readiness-gates-repair-recheck-synthesis-consensus-steward.md`

## Purpose

Plan what an experiment-local promotion-candidate draft would need to contain
against the accepted readiness gates, without creating `protocols/v5`.

## PROPOSAL

### 1. Sequencing Decision

Do the promotion plan first. Do not bundle it with the bootstrapping
self-review of the scaffold history.

Reason:

- the promotion plan translates accepted gates into the exact evidence and file
  surfaces a later move would need;
- the self-review should evaluate the scaffold history using those gates, not
  define the gates while reviewing itself;
- bundling them would blur plan, evidence, and self-evaluation.

The bootstrapping self-review should be a separate later sub-basin under the
guided/scaffold line, cross-referenced from this readiness basin.

### 2. Scope Boundary

This artifact is a plan only.

It does not:

- create `protocols/v5`;
- create selector guidance;
- create final protocol text;
- claim live-use readiness;
- claim public-evidence readiness;
- certify that v5 is ready for default recommendation.

The current state remains:

```text
readiness gates accepted; promotion evidence still absent
```

### 3. Candidate File Inventory

A later experiment-local promotion-candidate draft should describe a possible
`protocols/v5` folder with these files and purposes:

| Candidate file | Purpose | Gate relation |
| --- | --- | --- |
| `README.md` | Main v5 protocol entry, identity, claim ceiling, and entry order. | Gate A, Gate B, Gate F |
| `runner-card.md` | One-page first-use surface: choose route, maybe ask one bounded question, record floor, obey `next_allowed_action`. | Gate C, Gate D |
| `route-action-table.md` | Closed route enum, closed `next_allowed_action` enum, route/action transitions, and no-downgrade rules. | Gate D |
| `record-floor.md` | Four global fields and triggered-field rules. | Gate D |
| `boundary-examples.md` | Refusal, redirect, hidden-context block, handoff-only, closure, escalation, and pressure examples. | Gate E, Gate F |
| `promotion-evidence.md` | Evidence map, replay status, human review status, and unresolved promotion blockers. | Gate C, Gate E, Gate F, Gate H |
| `protocol-fingerprint.json` | Portable structure, entry order, claim ceiling, and local protocol metadata. | Gate G |

The file inventory is still candidate-only. A later implementation plan must
make it exact before any real `protocols/v5` creation.

File-purpose assignments to preserve teachability:

- Arc/RCD framing belongs in `README.md` and `route-action-table.md` as
  foreground-axis guidance, not as direct execution destinations.
- Escalation to `v3` or `v4-elegant` belongs in `route-action-table.md` and
  `boundary-examples.md`.
- Non-use, closure, redirect, refusal, and pressure handling belong in
  `boundary-examples.md`.
- Evidence state, unresolved blockers, and human/maintainer review status
  belong in `promotion-evidence.md`.
- Maintenance ownership and drift checks belong in `promotion-evidence.md` or
  a later exact maintenance checklist before any implementation move.

### 4. Selector And Guide-Surface Diff Plan

A later promotion implementation plan would need to inspect and propose diffs
for these surfaces:

- `protocols/README.md`
  - add v5 as a candidate or draft entry only if evidence gates pass;
  - preserve `v3` and `v4-elegant` roles;
  - state that v5 is placement/routing/cultivation, not replacement.
- `protocols/ProtocolGuide.md`
  - add a short decision rule for when v5 is appropriate;
  - keep v5 below `v3`/`v4-elegant` when explicit execution is already needed.
- root `README.md`
  - link v5 only after promotion is explicitly accepted;
  - avoid presenting v5 as the default protocol.
- `FIRST_PASS_GUIDE.md`
  - add first-pass language only after selector-entry replay passes.
- `CONTRIBUTING.md`, if present
  - add maintainer review expectations only after human-review requirements are
    accepted.

Diff plan constraints:

- no absolute local paths;
- preserve existing protocol roles;
- no default recommendation until separately validated;
- public-facing wording must carry the claim ceiling.

### 5. Evidence Map

Current evidence status against accepted gates:

| Gate | Status | Current evidence | Missing before promotion |
| --- | --- | --- | --- |
| Gate A: protocol identity | partially satisfied | packet and repaired gates distinguish v5 from v3/v4 and Arc/RCD | selector-facing wording review |
| Gate B: minimal surface | partially satisfied | candidate file inventory exists in this plan | exact file inventory and draft contents |
| Gate C: first-action learnability | not satisfied for promotion | guide and low-context work support prototype confidence | selector-to-runner-card replay, first-session learner trace, live or externally observed guided-human evidence |
| Gate D: transition and record invariants | partially satisfied | repaired gates and prior packet define route/action and record-floor constraints | replay against candidate route/action table and record-floor text |
| Gate E: boundary and safety behavior | not satisfied for promotion | hardening examples and repaired gates specify required cases | observed refusal, redirect, hidden-context, handoff, closure, escalation, and pressure replay |
| Gate F: public-evidence and institutional-claim ceiling | not satisfied for promotion | repaired gates name ceiling requirements | public-facing wording review and human/maintainer review |
| Gate G: repository rollout and selector entry | not satisfied for promotion | this plan names candidate files and surfaces | exact diffs, link/path checks, selector-entry replay, ownership and drift checks |
| Gate H: evidence strength and decision separation | partially satisfied | role rechecks are independent for gate acceptance | final promotion-candidate validation plus human/maintainer review |

### 6. Replay Plan

A later replay pass should be run before any `protocols/v5` implementation.

Required replay cases:

1. Selector entry
   - start from proposed selector wording;
   - reach `runner-card.md`;
   - identify the first move within one screen/page.
2. First session
   - start from `runner-card.md` alone;
   - choose one active route;
   - ask at most one bounded placement question or preserve/handoff/escalate;
   - write the four-field floor without turning it into intake.
3. Boundary behavior
   - refusal and closure;
   - redirect;
   - hidden-context block;
   - handoff-only;
   - escalation before overclaiming.
4. Pressure behavior
   - sponsor pressure;
   - maintainer pressure;
   - deadline pressure;
   - dissent or minority position;
   - affected parties;
   - cost-bearers.
5. Transition coverage
   - `ask_one`;
   - `continue_light`;
   - `preserve_only`;
   - `handoff_only`;
   - `escalate`;
   - `closed`.

Replay outputs should be markdown artifacts in the experiment area. They should
not mutate `protocols/v5`.

Each replay artifact should record:

- starting surface;
- chosen route;
- any bounded question asked;
- exact four-field floor: `mode`, `claim_ceiling`, `state_summary`,
  `next_allowed_action`;
- triggered fields used, if any;
- whether route and action values were valid closed-enum values;
- whether invalid route/action values were rejected;
- whether `ask_one` was consumed after one question;
- whether `escalate` or `closed` was protected from convenience downgrade;
- whether state was preserved across handoff, escalation, closure, or parking;
- where the runner or learner stalled;
- what wording, routing, or surface repair resolved the stall;
- evidence type: simulated, low-context agent replay, externally observed,
  human-reviewed, or live.

Pressure replay artifacts should also record whose perspective is protected and
how pressure failure is judged for affected parties and cost-bearers.

### 7. Human Or Maintainer Review Requirement

Before any promotion move, a human or maintainer review must explicitly check:

- public-facing claim ceiling;
- non-replacement of `v3` and `v4-elegant`;
- selector wording;
- refusal/redirect/hidden-context rights;
- authority-pressure handling;
- affected-party and cost-bearer representation;
- maintenance ownership and drift checks;
- whether evidence remains simulated, externally observed, or live.

Promotion should require human or maintainer review plus independent validation,
not either one alone.

### 8. Maintenance And Drift Checklist Requirement

Before any promotion-candidate implementation move, create an experiment-local
maintenance/drift checklist or equivalent section that records:

- owner or maintainer role;
- update triggers;
- selector drift review;
- guide-surface drift review;
- link/path check cadence;
- evidence-status refresh cadence;
- how stale or contradicted evidence blocks promotion;
- where maintenance decisions are recorded.

This checklist is required before implementation, not before this planning
proposal can be accepted.

### 9. Bootstrapping Self-Review Placement

The bootstrapping self-review should come after this plan.

Recommended later basin:

```text
../2026-07-02-V5GuidedUsabilityPrototype/refinements/2026-07-02-RunnableGuidanceScaffold/refinements/2026-07-03-V5ScaffoldBootstrappingSelfReview
```

If opened, that basin should ask:

- how the scaffold history itself followed or violated the emerging v5 gates;
- whether guided-usability work stayed light or became process-heavy;
- which moves were actually useful versus merely task-completing;
- whether v5 can evaluate its own creation history without circular promotion;
- what evidence from the scaffold history should count as replay evidence and
  what remains single-identity-weak.

It should not be merged with this promotion plan because it is evidence about
the development history, not the promotion plan itself.

### 10. Likely Validation Questions

Targeted validation should ask:

- operating-viability: is the file inventory and selector/guide diff plan
  concrete enough for a later implementation plan?
- conversation-ux or learning-facilitator: does the replay plan keep first use
  light enough?
- field-sociologist: are human review, pressure, public-evidence, and
  institutional-claim requirements strong enough?
- invariant-math: does the replay plan preserve route/action and record-floor
  invariants?

## Validation state

- implementation links:
- positive validation links:
  - `validation-v5-experiment-local-promotion-plan-operating-viability.md`
  - `validation-v5-experiment-local-promotion-plan-invariant-math.md`
  - `validation-v5-experiment-local-promotion-plan-conversation-ux.md`
  - `validation-v5-experiment-local-promotion-plan-learning-facilitator.md`
  - `validation-v5-experiment-local-promotion-plan-field-sociologist.md`
- interpretation links:
  - `interpretation-v5-experiment-local-promotion-plan-targeted-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: accepted as experiment-local planning surface; not
  promotion evidence and not authorization to create `protocols/v5`
