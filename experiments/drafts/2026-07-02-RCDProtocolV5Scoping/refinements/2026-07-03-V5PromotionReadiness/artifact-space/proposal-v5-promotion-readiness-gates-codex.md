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
promotion-candidate, not promotion-ready
```

The packet is coherent enough to evaluate as a candidate `v5` protocol shape.
It is not yet strong enough to publish as `protocols/v5`.

Why:

- the architecture is now stable enough to review directly;
- packet hardening has not found a blocking design flaw;
- the most recent hardening evidence is explicitly `single-identity-weak`;
- guided human-content evidence is simulated, not live;
- no repository/package/selector migration has been validated.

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
- Arc/RCD attention holder before route choice.

Pass condition:

- validators agree that `v5` has a distinct role and does not blur into
  `v3`, `v4`, Arc, or RCD.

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

- validators agree what belongs in `protocols/v5` and what remains supporting
  experiment material.

#### Gate C: Usability Evidence

The packet must be tested beyond simulated role-lens review.

Minimum evidence:

- at least one low-context agent replay from the packet or runner card;
- at least one guided human-content session, live or high-fidelity simulated
  with interruption/redirect/pressure;
- evidence that the first surface stays light and does not become an intake
  form.

Pass condition:

- the protocol can be entered quickly without losing stop, redirect, pressure,
  handoff, closure, or escalation.

#### Gate D: Boundary And Safety Behavior

The protocol must preserve hard stops and evidence limits.

Minimum evidence:

- refusal/closure behavior;
- redirect behavior;
- hidden-context blocking;
- sponsor or authority pressure;
- handoff without content continuation;
- escalation before overclaiming.

Pass condition:

- validators agree these are preserved as operational behavior, not just
  mentioned in prose.

#### Gate E: Repository Integration

Promotion must include an explicit repository plan.

Minimum plan:

- proposed `protocols/v5` file names;
- selector update strategy;
- references to Arc and RCD using portable repo-relative or public URLs;
- relationship to `protocols/v3` and `protocols/v4-elegant`;
- migration note from experiment packet to protocol text;
- what remains in `experiments/drafts`.

Pass condition:

- the repo can accept `v5` without breaking portability, selector clarity, or
  existing protocol roles.

#### Gate F: Evidence Strength

Promotion should not rely only on `single-identity-weak` evidence.

Minimum evidence:

- either independent subagent validations using established roles;
- or explicit human review;
- or both.

Pass condition:

- final readiness interpretation can distinguish independent validation from
  single-identity role-lens pressure.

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
- `ready_for_protocols_v5_draft`: enough gates pass to create a real
  `protocols/v5` draft artifact or folder in a separate implementation move.

### 5. Initial Recommendation

Do not create `protocols/v5` yet.

Next move should be validation of this readiness-gates proposal, preferably
using a subset or full set of the established roles:

- `basin-engineer`
- `conversation-ux`
- `invariant-math`
- `field-sociologist`
- `operating-viability`
- `learning-facilitator`
- `minimum-agent-runner`

Validation question:

```text
Are these the right gates for deciding whether the accepted experiment-local
packet can become protocols/v5, and what evidence or repair is missing before
promotion?
```

## Validation state

- implementation links:
- positive validation links:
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
- contradictory validation links:
- current acceptance state: accepted as readiness-gate repair surface; not
  accepted as final promotion decision instrument
