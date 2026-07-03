# Proposal: V5 Promotion Readiness Gates

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Readiness gates before any `protocols/v5` creation
**Depends on:** `../../artifact-space/interpretation-v5-experiment-packet-parent-incorporation-codex.md`, `../../artifact-space/interpretation-v5-packet-hardening-parent-incorporation-codex.md`, `../2026-07-03-V5ExperimentProtocolPacket/artifact-space/proposal-v5-experiment-protocol-packet-codex.md`

## Purpose

Define what must be true before the experiment-local `v5` packet can be
promoted into `protocols/v5`, and record the current readiness state without
creating protocol text.

## PROPOSAL

### 1. Current Readiness Claim

Current state:

```text
draftable_but_not_promotable at most
```

The packet is coherent enough to evaluate as a candidate `v5` protocol shape.
It is not yet strong enough to publish as `protocols/v5`.

Why:

- the architecture is now stable enough to review directly;
- packet hardening has not found a blocking design flaw;
- the most recent hardening evidence is explicitly `single-identity-weak`;
- guided human-content evidence is simulated, not live;
- no repository/package/selector migration has been validated;
- seven-role validation accepted these gates only as the right review surface
  to repair, not as a final promotion instrument.

### 2. Promotion Must Stay A Separate Decision

Creating `protocols/v5` should require a separate readiness interpretation.

It should not happen automatically from:

- packet acceptance;
- bounded hardening;
- parent scoping incorporation;
- convenience or momentum;
- a desire to close the task.

### 3. Readiness Gates

#### Gate A: Protocol Identity

`v5` must be stated as:

- placement, routing, and cultivation layer;
- not replacement for `v3` or `v4-elegant`;
- lightweight entry before heavier execution;
- Arc/RCD attention holder before route choice;
- Arc and RCD are foreground/source axes, not equivalent execution-route
  destinations.

Pass condition:

- the candidate text states the distinct v5 role in the first protocol-facing
  surface;
- selector wording does not imply that v5 replaces `v3` or `v4-elegant`;
- Arc/RCD are described as attention or source axes, while `v3` and
  `v4-elegant` remain execution pockets.

Fail condition:

- v5 is presented as a general successor to v3/v4;
- Arc or RCD are treated as direct protocol destinations rather than
  foregrounding or design-source axes;
- identity framing requires a runner to understand the whole taxonomy before
  taking a first action.

#### Gate B: Minimal Protocol Surface

The promotable surface must identify the minimum artifact set:

- main protocol text;
- one-page runner card;
- route/action table;
- record floor;
- boundary examples;
- guidance for when to escalate to `v3`, `v4`, Arc, or RCD;
- non-use and pressure handling.

Pass condition:

- each included file has a named function and entry order;
- support artifacts that remain in `experiments/drafts` are listed explicitly;
- the runner card stays one page or one screen-equivalent and points outward
  only when triggered.

Fail condition:

- promotion requires importing the whole experiment basin;
- the first surface becomes a full template or intake form;
- protocol files duplicate unresolved experiment debates rather than carrying
  a minimal usable surface.

#### Gate C: First-Action And Learnability Evidence

The packet must be tested beyond simulated role-lens review, with the first
action visible before taxonomy.

Minimum evidence:

- at least one selector-to-runner-card replay by a low-context agent;
- at least one first-session learner trace from the runner card alone;
- at least one guided human-content session with interruption, redirect, or
  pressure;
- notes on where the learner or runner stalled and what wording repaired it.

Pass condition:

- after selector entry, a runner can identify the first move within one
  screen/page;
- route choice happens before taxonomy explanation;
- the first move is either proceed, ask at most one bounded placement question,
  preserve state, hand off, escalate, or close;
- triggered fields remain runner-side support and are not asked as first-contact
  form fields;
- simulation and low-context replay may support `draftable_but_not_promotable`,
  but promotion requires live or externally observed guided-human evidence.

Fail condition:

- the first contact asks the human to fill the record floor;
- the guide requires taxonomy study before action;
- high-fidelity simulation is treated as enough for protocol promotion without
  live or externally observed human review.

#### Gate D: Transition And Record Invariants

The promotable surface must preserve the compact runtime invariants.

Minimum evidence:

- canonical route/action/transition matrix;
- replay over `ask_one`, `continue_light`, `preserve_only`, `handoff_only`,
  `escalate`, and `closed`;
- record-floor replay showing that global fields stay minimal.

Pass condition:

- exactly one active route is chosen at a time;
- route enum is closed for the promoted draft:
  - `v5_quick_guidance`
  - `v5_arc_framing`
  - `v5_rcd_placement`
  - `v5_two_axis_calibration`
  - `v4_elegant_continuation`
  - `v3_full_basin`
  - `handoff_only`
  - `parked`
  - `escalation_review`
  - `closed`
- `next_allowed_action` enum is closed for the promoted draft:
  - `ask_one`
  - `continue_light`
  - `preserve_only`
  - `handoff_only`
  - `escalate`
  - `closed`
- route choice precedes optional questioning;
- `ask_one` is consumed after one bounded question and cannot loop silently;
- `escalate` and `closed` cannot be downgraded by convenience;
- every returnable record preserves only the global floor:
  `mode`, `claim_ceiling`, `state_summary`, and `next_allowed_action`;
- source roles, redirects, refusals, pressure, handoff, and escalation remain
  triggered fields, not global intake fields.

Fail condition:

- route/action values are open-ended or ambiguous;
- asking can repeat without explicit reauthorization;
- handoff, escalation, or closure loses the previous state;
- record floors expand into a default schema before evidence justifies it.

#### Gate E: Boundary And Safety Behavior

The protocol must preserve hard stops and evidence limits.

Minimum evidence:

- refusal/closure behavior;
- redirect behavior;
- hidden-context blocking;
- sponsor or authority pressure;
- handoff without content continuation;
- escalation before overclaiming;
- pressure cases covering sponsor pressure, maintainer pressure, deadline
  pressure, dissent or minority position, affected parties, and cost-bearers.

Pass condition:

- observed replay or live evidence shows that these are operational behavior,
  not only mentioned in prose;
- refusal and closure do not trigger post-refusal elicitation;
- hidden context is not reconstructed;
- redirects preserve the user-provided direction rather than routing back to
  the agent's previous plan;
- handoff can stop content continuation while carrying returnable state.

Fail condition:

- validators can only find boundary behavior as aspirational wording;
- pressure causes the runner to continue, infer hidden content, or overclaim;
- a stopped or redirected run reopens without an explicit new user move.

#### Gate F: Public-Evidence And Institutional-Claim Ceiling

Promotion must not imply a stronger claim than the evidence supports.

Minimum evidence:

- protocol-facing wording that states the claim ceiling;
- explicit notes on what v5 does not certify;
- human or maintainer review of the public-facing claim.

Pass condition:

- `protocols/v5` wording does not imply final safety proof;
- v5 is not described as replacing v3 or `v4-elegant`;
- no public-evidence readiness claim is made unless public-evidence machinery
  exists;
- no certified live-use reliability claim is made from simulated evidence;
- selector wording preserves these ceilings.

Fail condition:

- the published location itself is allowed to carry unbounded authority;
- public-facing text says or implies that v5 is mature because it was promoted;
- human review is absent for claims involving people, pressure, refusal, or
  public evidence.

#### Gate G: Repository Rollout And Selector Entry

Promotion must include an explicit repository plan.

Minimum plan:

- proposed `protocols/v5` file names, provisionally:
  - `README.md`
  - `runner-card.md`
  - `route-action-table.md`
  - `record-floor.md`
  - `boundary-examples.md`
  - `promotion-evidence.md`
  - `protocol-fingerprint.json`
- selector update strategy;
- exact guide surfaces to review, at minimum `protocols/README.md`,
  `protocols/ProtocolGuide.md`, root `README.md`, `FIRST_PASS_GUIDE.md`, and
  `CONTRIBUTING.md` if present;
- references to Arc and RCD using portable repo-relative or public URLs;
- relationship to `protocols/v3` and `protocols/v4-elegant`;
- migration note from experiment packet to protocol text;
- what remains in `experiments/drafts`;
- link/path checks;
- maintenance ownership, update triggers, and drift checks.

Pass condition:

- a low-context runner can enter from the selector and reach the runner card;
- the repo can accept `v5` without breaking portability, selector clarity, or
  existing protocol roles;
- exact files to create or edit are known before promotion starts;
- the promotion plan states which experiment materials remain non-canonical.

Fail condition:

- rollout is described only by intent, not by file surfaces;
- selector entry is not replayed;
- maintenance burden is unowned;
- absolute local paths appear in proposed protocol surfaces.

#### Gate H: Evidence Strength And Decision Separation

Promotion should not rely only on `single-identity-weak` evidence.

Minimum evidence:

- independent role validation of the final promotion-candidate surface;
- explicit human or maintainer review;
- live or externally observed guided-human evidence for promotion;
- evidence map distinguishing simulated replay, low-context agent replay,
  human review, and live use.

Pass condition:

- final readiness interpretation distinguishes independent validation from
  single-identity role-lens pressure;
- placeholder scaffolds do not count as evidence;
- human review and independent validation are both present for promotion;
- a readiness pass authorizes only a separate promotion implementation move,
  not automatic `protocols/v5` creation.

Fail condition:

- role agreement substitutes for observed behavior where behavior is required;
- human review is optional for human-pressure and public-claim surfaces;
- promotion happens in the same move as readiness interpretation.

### 4. Readiness Outcomes

This basin should allow three possible outcomes:

```text
not_ready
draftable_but_not_promotable
ready_for_protocols_v5_draft
```

Definitions:

- `not_ready`: major architecture or evidence gap remains.
- `draftable_but_not_promotable`: a candidate `protocols/v5` draft can be
  written in the experiment basin for review, but not installed.
- `ready_for_protocols_v5_draft`: enough gates pass to create a draft
  `protocols/v5` folder or artifact in a separate implementation move, with
  no default selector recommendation and no final safety, UI, schema, or
  public-evidence claim unless separately validated.

### 5. Post-Validation Repair Recommendation

Do not create `protocols/v5` yet.

The seven-role validation accepted this proposal only as the right review
surface to repair. This repaired version should receive targeted recheck from
the roles most affected by the repair:

- `conversation-ux`
- `invariant-math`
- `field-sociologist`
- `learning-facilitator`
- `operating-viability` or `minimum-agent-runner`

Recheck question:

```text
Does the repaired gate set now provide executable promotion-readiness criteria
while still keeping protocols/v5 creation blocked until a separate promotion
decision?
```

## Validation state

- implementation links:
- positive validation links:
  - `validation-v5-promotion-readiness-gates-repair-recheck-invariant-math.md`
  - `validation-v5-promotion-readiness-gates-repair-recheck-conversation-ux.md`
  - `validation-v5-promotion-readiness-gates-repair-recheck-learning-facilitator.md`
  - `validation-v5-promotion-readiness-gates-repair-recheck-field-sociologist.md`
  - `validation-v5-promotion-readiness-gates-repair-recheck-operating-viability.md`
- mixed validation links:
  - `validation-v5-promotion-readiness-gates-basin-engineer.md`
  - `validation-v5-promotion-readiness-gates-conversation-ux.md`
  - `validation-v5-promotion-readiness-gates-invariant-math.md`
  - `validation-v5-promotion-readiness-gates-field-sociologist.md`
  - `validation-v5-promotion-readiness-gates-operating-viability.md`
  - `validation-v5-promotion-readiness-gates-learning-facilitator.md`
  - `validation-v5-promotion-readiness-gates-minimum-agent-runner.md`
- interpretation links:
  - `interpretation-v5-promotion-readiness-gates-seven-role-evaluation-consensus-steward.md`
  - `interpretation-v5-promotion-readiness-gates-repair-recheck-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: accepted as repaired readiness-gate set; not
  promotion evidence and not authorization to create `protocols/v5`
