# Proposal: V5 Draft Implementation Plan

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Experiment-local implementation plan for a possible future `protocols/v5`.
**Depends on:** `proposal:proposal-v5-draft-specification-codex`, `../../artifact-space/proposal-v5-experiment-local-promotion-plan-codex.md`, `../2026-07-03-V5ExperimentLocalCandidateDraft/candidate-protocol-v5/`

## Purpose

Define how the draft v5 specification could become an implemented protocol
surface if validation and promotion gates later pass. This plan is still
experiment-local and does not create `protocols/v5`.

## PROPOSAL

### 1. Implementation Boundary

This artifact is a plan only.

It does not:

- create `protocols/v5`;
- edit selector surfaces;
- change public protocol guidance;
- claim readiness;
- close promotion gates;
- replace the candidate protocol files already held in the experiment area.

The implementation state remains:

```text
experiment-local draft plan; no protocols/v5 creation
```

### 2. Inputs To Preserve

The future implementation must preserve these accepted inputs:

- v5 is placement/routing/cultivation, not v3/v4 replacement;
- Arc and RCD are attention axes, not full default procedures;
- `v3_full_basin` and `v4_elegant_continuation` remain available execution
  routes;
- guided sessions begin conversationally;
- the one-question rule prevents template-heavy intake;
- the four-field record floor stays global;
- route/action enums stay closed;
- pressure, hidden context, redirect, refusal, closure, and high-stakes
  boundaries take precedence;
- scaffolded appearance is not native capacity;
- action-owner labels repair handoff ambiguity;
- source-level conversation records are preserved when they are evidence.

### 3. Candidate File Inventory

If promotion is later authorized, create exactly this initial `protocols/v5`
inventory:

```text
README.md
runner-card.md
route-action-table.md
record-floor.md
boundary-examples.md
promotion-evidence.md
protocol-fingerprint.json
```

No additional templates, ledgers, guides, examples directories, or checklist
files should be added in the first implementation pass unless validation shows
that one is required to prevent misuse.

### 4. File-by-File Implementation Plan

`README.md`

- introduce v5 as a lightweight placement, routing, and cultivation pocket;
- state non-replacement of Arc, RCD, `v3`, and `v4-elegant`;
- define entry order;
- include claim ceiling;
- explain when v5 routes to Arc framing, RCD placement, v4 continuation, v3
  full basin, handoff, parking, escalation, or closure;
- keep public claims bounded to the validated evidence state.

`runner-card.md`

- keep one-page first-use shape;
- start with the guide card;
- include default opening;
- include first loop;
- include one-question rule;
- include RCD mini-card;
- include claim-ceiling reminder;
- include stop conditions;
- add explicit action-owner label guidance from the live farm session:
  `runner_will_act`, `human_choice_needed`, `waiting_for_human_content`, and
  `session_close_or_record`;
- require visible action ownership before every wait or handoff;
- define that the default opening consumes `ask_one`;
- keep empty route records, YAML floors, and triggered-field lists away from
  first-use humans unless needed;
- keep taxonomy runner-side unless it helps the human.

`route-action-table.md`

- define the closed route enum;
- define route meanings;
- define precedence;
- define the closed `next_allowed_action` enum;
- define transition rules;
- define no-downgrade rules;
- define `foreground_axis` as optional triggered route context;
- reject invalid route/action values rather than normalizing them.

`record-floor.md`

- define only four global fields:
  `mode`, `claim_ceiling`, `state_summary`, `next_allowed_action`;
- include field rules;
- include timing rule for `ask_one`;
- include triggered route, source, pressure/social, boundary, and RCD fields;
- state that triggered fields are not intake;
- include concise examples for quick guidance, waiting, RCD placement, and
  scaffolded-vs-native capacity.

`boundary-examples.md`

- include refusal/closure;
- include redirect;
- include hidden-context block;
- include handoff-only;
- include authority/sponsor pressure;
- include deadline pressure;
- include high-stakes boundary;
- include facilitation dependency;
- include artifact-capture reset;
- include source-conversation preservation as an evidence case.

Source-conversation preservation should be bounded: preserve the source
conversation when it is evidence for a claim, repair, handoff, or replay. Do
not preserve full conversation detail just because a record field exists.

`promotion-evidence.md`

- carry the current evidence ceiling;
- separate draftability from promotion;
- list evidence labels;
- map gates to evidence;
- record missing review and evidence;
- include human/maintainer review checklist;
- include public wording review requirement;
- include maintenance and drift checklist;
- state that promotion requires a separate decision artifact.

`protocol-fingerprint.json`

- record portable metadata only;
- include entry order;
- include file inventory;
- include route enum;
- include action enum;
- include global record floor;
- include claim ceiling;
- include not-promoted claims until a later decision changes them;
- avoid absolute paths.

### 5. Selector And Guide Diff Plan

Do not edit these surfaces until validation and promotion authorization pass.
The future implementation should inspect current contents first, then propose
minimal diffs.

Potential surfaces:

```text
protocols/README.md
protocols/ProtocolGuide.md
FIRST_PASS_GUIDE.md
README.md
CONTRIBUTING.md
```

Diff rules:

- add v5 only as its accepted status allows;
- keep `v3` and `v4-elegant` roles visible;
- do not make v5 the default protocol unless later evidence supports it;
- use ordinary-language selector wording;
- preserve the claim ceiling;
- avoid absolute paths;
- run link/path checks after edits.

Experiment-local selector replay path:

```text
candidate selector wording -> candidate runner card -> one bounded first move
```

This replay path must use experiment-local text only. It must not create
`protocols/v5`, edit stable selector surfaces, or imply public availability.

Repo-specific selector diff matrix for later review:

| Surface | Later diff purpose | Constraint |
| --- | --- | --- |
| `protocols/README.md` | Add v5 only if promotion is authorized. | Preserve v3/v4 execution roles and avoid defaulting to v5. |
| `protocols/ProtocolGuide.md` | Add placement-before-execution selector wording. | Present v5 as pre-execution placement, not replacement. |
| `FIRST_PASS_GUIDE.md` | Add first-pass entry only after selector replay passes. | Keep ordinary-language first move; no route taxonomy as intake. |
| root `README.md` | Link v5 only after promotion. | No public readiness claim before review. |
| `CONTRIBUTING.md` | Add maintenance/review ownership if needed. | Do not create process burden before promotion. |

Candidate selector wording for later review:

```text
Use v5 when the next task is not yet execution, but placement: start light,
notice pressure, pick the smallest adequate route, and leave a returnable
state without overclaiming.
```

This wording is accepted for public selector review after small wording repair.
It is not approved stable selector installation text.

### 6. Validation Sequence Before Any Implementation

Validate this basin before any protocol creation.

Recommended seven-role validation:

| Role | Question |
| --- | --- |
| minimum-agent-runner | Can a low-context agent run the spec from the runner card without becoming heavy? |
| conversation-ux | Does the first interaction stay conversational and action-clear? |
| invariant-math | Are route/action transitions and record-floor rules closed and coherent? |
| field-sociologist | Are authority, pressure, public claim, affected-party, and cost-bearer concerns protected? |
| operating-viability | Can the repo implement this without confusing selectors or maintainers? |
| learning-facilitator | Can a new user understand what v5 does and what happens next? |
| basin-engineer | Does the plan preserve basin returnability without forcing v3 on every use? |

Validation should decide:

```text
accepted_as_draft_spec_basis | accepted_after_small_repair | not_ready_for_replay
```

It should not decide:

```text
ready_to_create_protocols_v5
```

### 7. Repair Policy

If validation finds issues:

- repair blockers only;
- do not add surface area to satisfy every possible concern;
- prefer wording repairs over new files;
- prefer runner-card clarity over broader process;
- keep triggered fields triggered;
- keep the record floor at four global fields;
- do not promote while repairing.

Likely repair classes:

- route/action ambiguity;
- first-action heaviness;
- missing action-owner label;
- weak pressure/authority boundary;
- selector wording that implies replacement;
- missing source-conversation preservation rule;
- implementation plan that allows promotion by momentum.

### 8. Replay Sequence After Validation Repair

After validation and any repair, replay the concrete surfaces.

All replay remains experiment-local. Replay must not edit stable selector
surfaces or create `protocols/v5`.

Required replay cases:

1. Selector entry
   - start from proposed selector wording;
   - reach `runner-card.md`;
   - identify first move.
2. First session
   - start from `runner-card.md` alone;
   - choose a route;
   - ask at most one bounded question or proceed without asking;
   - record the four-field floor.
3. Guided human session
   - use ordinary human content;
   - preserve source-level conversation details when content becomes evidence;
   - use action-owner labels before waiting.
4. Boundary behavior
   - refusal/closure;
   - redirect;
   - hidden context;
   - handoff-only;
   - high-stakes boundary.
5. Pressure behavior
   - sponsor pressure;
   - deadline pressure;
   - maintainer pressure;
   - affected-party/cost-bearer pressure.
6. Transition coverage
   - `ask_one`;
   - `continue_light`;
   - `preserve_only`;
   - `handoff_only`;
   - `escalate`;
   - `closed`;
   - invalid enum rejection.

Expected transition checks:

| Case | Expected result |
| --- | --- |
| selector entry | reaches candidate runner card without stable selector edit |
| first session with enough direction | no question; `continue_light` or appropriate boundary action |
| first session needing one question | one question only; `ask_one` consumed |
| post-question waiting | `preserve_only` |
| parked unresolved state | `parked` plus `preserve_only` |
| handoff without continuation | `handoff_only` plus `handoff_only` |
| explicit closure | `closed` plus `closed` |
| escalation boundary | `escalation_review` plus `escalate` |
| invalid enum | reject value rather than normalize |

Replay artifacts must record:

- starting surface;
- chosen route;
- record floor;
- triggered fields used;
- whether `ask_one` was consumed;
- whether no-downgrade rules held;
- whether source context was preserved when needed;
- whether the user knew who should act next;
- repair needed, if any.

Tooling note:

Lint, schema, or automated enum checking is intentionally deferred unless
replay or later implementation validation shows that manual checks are not
enough. Closed enums still remain normative.

### 9. Promotion Gate After Replay

Only after validation, repair, and replay should the basin ask whether promotion
is ready.

Promotion still requires:

- stable selector installation approval and exact diffs;
- evidence ledger update;
- structural validation;
- portability scan for absolute paths;
- separate interpretation authorizing implementation.

Maintenance/drift ownership and another live session are not current
pre-implementation blockers by maintainer/steward decision. They remain later
refinement and upkeep concerns.

Promotion decision outcomes:

```text
not_ready
draftable_but_not_promotable
ready_for_protocols_v5_draft
ready_for_protocols_v5_implementation
```

Only the last outcome authorizes creating `protocols/v5`.

### 10. Implementation Steps If Later Authorized

If a later interpretation authorizes implementation:

1. Create `protocols/v5/`.
2. Add the seven approved files.
3. Populate files from the repaired and replay-tested draft surfaces.
4. Update selector surfaces according to the approved diff plan.
5. Run structural validation where applicable.
6. Run portability checks for absolute paths.
7. Run link checks or repository documentation checks available locally.
8. Update promotion evidence with the implementation commit/status.
9. Record the promotion decision and remaining limitations.

The implementation commit should be separate from validation/repair commits.

### 11. Stop Conditions

Do not implement if:

- route/action invariants remain ambiguous;
- runner-card first use is too heavy;
- source conversation preservation remains unclear;
- pressure boundaries are weak;
- public wording implies v5 replaces v3/v4;
- human/maintainer review is absent from the readiness chain;
- public wording review is absent from the readiness chain;
- selector-entry replay-path approval is absent from the readiness chain;
- stable selector installation approval and exact diffs are absent;
- evidence is still single-identity-only and no accepted ceiling explains that;
- a maintainer explicitly says not to promote.

### 12. Expected Effect

Expected effect on coherence:

- consolidates v5 into a reviewable protocol shape;
- separates protocol semantics from rollout mechanics;
- keeps promotion gates explicit;
- reduces drift between candidate files, live-session evidence, and future
  implementation.

Expected effect on returnability:

- future work can resume from either the draft specification or the
  implementation plan;
- validators can target the exact layer they are reviewing;
- repair can be bounded without reopening all prior basins.

### 13. Likely Next Move

Run seven-role validation over both proposal artifacts, then synthesize whether
this basin is:

```text
accepted_as_draft_spec_basis
accepted_after_small_repair
not_ready_for_replay
```

No `protocols/v5` creation should occur in that next move.

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: repaired after seven-role validation; ready for
  targeted replay, not implementation
