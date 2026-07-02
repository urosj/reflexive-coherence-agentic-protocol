# Proposal: V5 Minimal Protocol Pocket

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Proposal
**Scope:** First direct candidate shape for a minimal v5 protocol pocket
**Depends on:** `interpretation-v5-original-questions-checkpoint-codex.md`, `implementation-v5-placement-routing-execution-map-codex.md`, `proposal-v5-compact-runner-guide-prototype-codex.md`, `interpretation-rcd-v5-scoping-decision-codex.md`

## Purpose

Propose the smallest `v5` protocol pocket that directly answers the original
scoping questions while preserving the adoption-friction evidence already
validated in this basin. This is a proposal for validation, not promoted
protocol guidance.

## PROPOSAL

### 1. Claim Ceiling

This proposal defines a candidate minimal `v5` pocket shape.

It does not:

- create `protocols/v5/`;
- change selector guidance;
- make RCD mandatory for ordinary basins;
- replace `v3` or `v4-elegant`;
- finalize guide text, record schema, UI, or templates.

Validation should judge whether this is the right first pocket shape to turn
into a prototype design basin.

### 2. What V5 Is

`v5` is a lightweight placement and cultivation pocket.

Its job is to help a human or agent decide what kind of work is happening
before selecting a heavier protocol surface. It keeps first contact
conversational, identifies whether the pressure is about contact, development,
coherence maintenance, or compact continuation, and leaves a small returnable
record that constrains the next action.

Compact definition:

```text
v5 places the move, routes the work, scaffolds the next question, and records
the smallest returnable state.
```

`v5` is not the execution machinery for contested coherence. That remains the
role of `v3` and, when bounded enough, `v4-elegant`.

### 3. How Arc and RCD Combine

Arc and RCD combine as two axes of attention inside one field, not as two
sequential protocols.

The Arc axis asks:

```text
What is appearing, what kind of thing is it, what boundary or support makes it
possible, and what can be honestly claimed?
```

The RCD axis asks:

```text
What conditions would allow the desired property to arise, stabilize, vary,
recover, transfer, and become more native?
```

`v5` does not run the full Arc or full RCD spiral by default. It asks enough to
place the foreground attention:

- foreground Arc when contact with the appearance is unclear;
- foreground RCD when continuity of conditions is unclear;
- keep both visible when an appearance reveals missing conditions or a
  condition changes what can be seen;
- route to `v3` or `v4` when the issue is no longer placement but explicit
  coherence execution.

Minimal two-axis reset:

```text
What is appearing?
What condition is shaping it?
What can we honestly claim?
What needs foreground attention next?
```

### 4. What V5 Adds Beyond V3/V4

`v3` already provides heavy explicit basin discipline for proposal,
validation, implementation, interpretation, hardening, returnability, and
contested coherence.

`v4-elegant` provides compact continuation when a basin already has enough
structure to compress without hiding meaning.

`v5` adds the missing pre-execution layer:

- placement before protocol selection;
- conversational entry before artifact load;
- Arc/RCD attention calibration before execution;
- condition-development framing without forcing every case into full RCD;
- lightweight refusal, redirect, handoff, and escalation behavior;
- minimal returnable records for quick continuation or safe stopping.

The point is not more validation machinery. The point is better entry and
routing before machinery is chosen.

### 5. Minimum Repository Artifact Set

If a `v5` pocket is later created, the minimum repository shape should be:

1. `README.md`
   - status, selector relation, non-replacement claim, and entry rule;
2. `RunnerGuide.md`
   - compact conversational runner card and stop/escalate rules;
3. `RoutingRules.md`
   - when to stay in quick guidance, foreground Arc, foreground RCD, route to
     `v3`, or route to `v4-elegant`;
4. `RecordFloor.md`
   - action-conditioned record floors using `next_allowed_action`;
5. `examples/minimal-session.md`
   - one complete first usable example with claim ceiling intact.

Do not create a template library, dashboard, full RCD ledger set, or public
evidence apparatus in the first pocket. Those belong behind later validation
gates.

### 6. Minimum Session Record

The smallest returnable `v5` session record should be:

```yaml
mode:
placement:
claim_ceiling:
state_summary:
next_allowed_action:
```

Where:

- `mode` names the current light mode;
- `placement` names the foreground route: quick, Arc, RCD, `v3`, `v4`, or
  escalation candidate;
- `claim_ceiling` prevents promotion by tone;
- `state_summary` preserves what must be carried forward without inventing
  agreement;
- `next_allowed_action` constrains the next runner.

Add trigger fields only when needed:

```yaml
human_content:
agent_scaffold:
becoming_reading:
development_reading:
redirected_from:
redirected_to:
refused_content:
missing_content:
pressure_signal:
escalation_reason:
source_pointer:
owner_or_next_actor:
handoff_constraint:
```

### 7. Routing Rules

Start with quick guidance when:

- the user needs orientation, not a full basin;
- one bounded question can clarify the next move;
- the claim ceiling can remain a pulse, note, or parked record.

Foreground Arc when:

- the class of what appeared is unclear;
- a result is surprising, seductive, anomalous, or unstable;
- support, withdrawal, naturalization, or claim ceiling is the live question;
- the field needs contact before organization.

Foreground RCD when:

- loops repeat without accumulating;
- a desired property appears only under support;
- the question is about aims, conditions, supports, rhythms, measures,
  stewardship, or renewed attunement;
- the field needs continuity of conditions rather than another isolated
  encounter.

Route to `v3` when:

- claims are contested or promotion-grade;
- validation and artifact-chain integrity matter;
- multi-agent basin structure is needed;
- public evidence, hardening, or returnability cannot stay lightweight.

Route to `v4-elegant` when:

- the basin is already shaped enough to continue compactly;
- the main problem is communication density rather than unresolved placement;
- compact continuation will reduce noise without hiding context.

Escalate rather than continue light when:

- hierarchy, deadline, group, public-evidence, or hidden-context pressure
  threatens redirect/refusal rights or claim integrity;
- the runner would need to reconstruct hidden context;
- light guidance starts recreating full basin structure.

### 8. First Usable Protocol Draft

The first usable `v5` draft is a five-move conversational loop:

```text
1. Start light.
2. Ask one placement-revealing question.
3. Choose the foreground route.
4. Record the smallest returnable state.
5. Continue, hand off, stop, or escalate according to next_allowed_action.
```

Default opening:

```text
What is appearing here, and what should we preserve or move next?
```

If the user needs choices, offer plain-language routes:

- keep this as a quick pulse;
- frame the unknown;
- place the development conditions;
- create a basis for a basin;
- continue compactly from known structure;
- escalate into heavier coherence maintenance.

Do not begin by teaching the taxonomy. Use the taxonomy to keep the runner from
choosing the wrong level of machinery.

### 9. Proposed Continuation

Use this proposal as the target for seven-role validation.

Validation should decide whether this is:

- coherent enough as a first `v5` pocket shape;
- small enough to avoid ledger capture;
- distinct enough from `v3`/`v4`;
- faithful enough to Arc and RCD;
- concrete enough for a prototype draft.

### 10. Why This Over Alternatives

This proposal rejects three alternatives:

- treating RCD as only a `v3` wording update, because it adds a
  condition-development axis;
- creating a full `v5` folder immediately, because the pocket shape still
  needs validation;
- continuing only enum/replay hardening, because that improves details without
  answering what `v5` is.

The proposed middle path is a validated minimal pocket shape before promotion.

### 11. Expected Effect on Coherence

Expected coherence gain:

- separates placement from execution;
- keeps Arc and RCD related without collapsing either into the other;
- preserves `v3`/`v4` as execution surfaces;
- gives guided usability a protocol-level role rather than a side concern;
- prevents claim inflation by making claim ceiling and routing explicit.

Expected coherence risk:

- the pocket could still become a routing checklist;
- `placement` could be too broad unless examples constrain it;
- weak agents may expose taxonomy too early;
- RCD might still be flattened if the route labels replace field contact.

### 12. Expected Effect on Returnability

Expected returnability gain:

- later agents can recover why a move stayed light, foregrounded Arc,
  foregrounded RCD, routed to `v3`, or routed to `v4`;
- the minimal session record preserves enough for handoff without requiring
  full transcript recovery;
- the repository artifact set is small enough to read before use.

Remaining returnability gap:

- no live replay has tested the full pocket;
- no examples yet show multi-cycle RCD return;
- no selector integration exists;
- enum coverage hardening remains optional but incomplete.

### 13. Likely Validation Questions

Validators should check:

- Does the proposal answer the six original `v5` questions directly?
- Does it keep `v5` distinct from `v3` and `v4`?
- Does it combine Arc and RCD as axes rather than phases?
- Is the artifact set minimal enough for real use?
- Are routing rules clear enough for weak agents and humans?
- Does the first usable draft avoid taxonomy-first intake?
- What must change before a real `protocols/v5/` prototype can be created?

## Validation state

- implementation links:
- positive validation links:
- mixed validation links: `validation-v5-minimal-protocol-pocket-basin-engineer.md`, `validation-v5-minimal-protocol-pocket-conversation-ux.md`, `validation-v5-minimal-protocol-pocket-invariant-math.md`, `validation-v5-minimal-protocol-pocket-field-sociologist.md`, `validation-v5-minimal-protocol-pocket-operating-viability.md`, `validation-v5-minimal-protocol-pocket-learning-facilitator.md`, `validation-v5-minimal-protocol-pocket-minimum-agent-runner.md`
- interpretation links: `interpretation-v5-minimal-protocol-pocket-seven-role-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: bounded mixed-positive as a prototype target after
  seven-role validation; not final `v5` protocol text, selector guidance,
  schema, UI, template set, or `protocols/v5` creation
