# V5 Promotion Readiness

Refinement basin for deciding what must be true before the experiment-local
`v5` packet can become `protocols/v5`.

## Purpose

This basin separates readiness review from promotion. The parent scoping basin
has an accepted packet and bounded hardening, but it still has weaker evidence
and no live-use proof. This basin asks whether that is enough, what is missing,
and what gate must pass before creating protocol files.

## Local stance

- this basin uses graph-authoritative local structure via `artifact-space/graph.json`
- this basin keeps markdown as the semantic layer
- this basin does not create `protocols/v5`
- readiness must be explicit, not inferred from momentum
- promotion, if accepted later, should be a separate implementation move

## Entry order

1. `basin-fingerprint.json`
2. `bootstrap-a1.md`
3. `artifact-space/index.md`
4. `artifact-space/graph.json`
5. `artifact-space/proposal-v5-promotion-readiness-gates-codex.md`

## Parent Inputs

- `../../artifact-space/interpretation-v5-experiment-packet-parent-incorporation-codex.md`
- `../../artifact-space/interpretation-v5-packet-hardening-parent-incorporation-codex.md`
- `../2026-07-03-V5ExperimentProtocolPacket/artifact-space/proposal-v5-experiment-protocol-packet-codex.md`

## Current Local State

- `artifact-space/proposal-v5-promotion-readiness-gates-codex.md`
  - proposes readiness gates before `protocols/v5`
  - says current state is promotion-candidate, not promotion-ready
  - defines outcomes: `not_ready`, `draftable_but_not_promotable`, and
    `ready_for_protocols_v5_draft`
  - recommends validating the gates before any protocol creation
- seven role validations now exist for the readiness-gates proposal:
  - basin-engineer
  - conversation-ux
  - invariant-math
  - field-sociologist
  - operating-viability
  - learning-facilitator
  - minimum-agent-runner
- `artifact-space/interpretation-v5-promotion-readiness-gates-seven-role-evaluation-consensus-steward.md`
  - accepts the gates as the right review surface to repair
  - does not accept them as a final promotion decision instrument
  - records the current state as `draftable_but_not_promotable` at most
  - keeps `protocols/v5` creation blocked
- repaired readiness-gates proposal:
  - adds pass/fail thresholds
  - adds first-action and learnability criteria
  - adds transition and record-floor invariant criteria
  - adds public-evidence and institutional-claim ceilings
  - adds repository rollout and selector-entry criteria
  - keeps promotion as a separate implementation decision
- `artifact-space/interpretation-v5-promotion-readiness-gates-repair-recheck-synthesis-consensus-steward.md`
  - records positive targeted rechecks from invariant-math,
    conversation-ux, learning-facilitator, field-sociologist, and
    operating-viability
  - accepts the repaired gates as readiness criteria
  - says promotion evidence is still absent
  - keeps `protocols/v5` creation blocked
- `artifact-space/proposal-v5-experiment-local-promotion-plan-codex.md`
  - translates accepted gates into an experiment-local promotion plan
  - names candidate `protocols/v5` file inventory and file purposes
  - names selector and guide-surface diff plan
  - records evidence map, replay plan, and human/maintainer review requirement
  - explicitly says `protocols/v5` is still not created
  - recommends bootstrapping self-review as a separate later sub-basin under
    the runnable guidance scaffold line
- scaffold bootstrapping self-review now exists under the runnable guidance
  scaffold line and accepts the scaffold history map as bounded evidence input:
  - scaffold history supports replay design for redirect, refusal, hard stop,
    re-entry, bare-metadata failure, and `next_allowed_action`
  - scaffold history does not prove v5 readiness, live usability, pressure
    robustness, public-evidence readiness, or `protocols/v5` creation
- RCD Agentic Guide fit review exists under this readiness basin and accepts
  guide fit as comparative design-fit evidence:
  - no inexpressible essential guide gap was found
  - future candidate text should include the RCD route mini-card,
    scaffolded-vs-native examples, support debt, high-stakes boundaries,
    facilitation dependency, artifact-capture correction, and
    ordinary-language entry
- `refinements/2026-07-03-V5ExperimentLocalCandidateDraft/`
  - contains concrete candidate protocol surfaces in `candidate-protocol-v5/`
  - uses the exact future file inventory: `README.md`, `runner-card.md`,
    `route-action-table.md`, `record-floor.md`, `boundary-examples.md`,
    `promotion-evidence.md`, and `protocol-fingerprint.json`
  - is experiment-local only and does not create `protocols/v5`
  - has positive targeted validation and replay
  - replay covers selector entry, first session, boundary behavior, pressure
    behavior, transition coverage, and invalid enum rejection
  - no blocker repair was required
  - now has guided-human session simulation evidence under the ceiling
    `externally_observed_simulated_guided_human_session`
  - the guided simulation is positive after transcript-local invariant repair:
    the candidate runner card preserved redirect, sponsor/deadline pressure,
    scaffolded-vs-native concern, claim ceiling, and closure/refusal
    boundaries under guided stress
  - this is stronger than replay, but still weaker than live human validation,
    maintainer approval, or independent/native pressure discrimination
  - now has live guided-human farm session evidence under the ceiling
    `live_guided_human_session_with_trace`
  - the live trace produced a concrete pasture patch-role artifact and
    orchard-garden intervention hypothesis
  - the live trace exposed a handoff ambiguity that was repaired by explicit
    action-owner labels
  - this is stronger than simulated evidence, but still weaker than independent
    observation, explicit maintainer approval, public selector review, or
    ecological/domain validation
- user-supplied review now evaluates candidate surfaces and public claim
  ceilings:
  - it supports the framing that `v5` is a protocol for uncertainty, not
    certainty
  - it treats self-limiting behavior as core architecture for preventing
    premature closure
  - it adds active risks around permanent limbo, weak-agent trigger detection,
    route working-memory burden, scaffolding as developmental bridge, and
    over-cautious escalation
  - it is review evidence, not live validation, maintainer approval, or
    promotion authorization
- `refinements/2026-07-03-V5DraftSpecificationAndImplementationPlan/`
  - consolidates the current candidate surfaces into a draft v5 specification
    and implementation plan
  - states v5 as a lightweight placement, routing, and cultivation pocket
  - preserves Arc/RCD attention axes and v3/v4 non-replacement
  - incorporates live-session repairs: source conversation preservation and
    explicit action-owner labels
  - defines future file inventory, selector/guide diff plan, validation,
    replay, promotion gates, implementation steps, and stop conditions
  - has seven-role validation with consensus `accepted_after_small_repair`
  - has the small repair applied for first-use clarity, route recording,
    transition rules, action-owner labels, pressure ceilings, selector replay
    path, and validation outcome vocabulary
  - has positive repaired replay for selector entry, first session, boundary
    behavior, pressure behavior, transition coverage, and invalid enum
    rejection
  - now has user-supplied consolidated review resolving the human/maintainer
    review gate and accepting the repaired draft for promotion planning
  - candidate public wording review accepts the selector wording and README
    claim ceiling after small repair
  - selector-entry approval accepts the experiment-local replay path from
    repaired selector wording to runner card to one bounded first move
  - maintenance/drift ownership and another live session are no longer
    pre-implementation blockers by maintainer/steward decision
  - remains experiment-local and does not create `protocols/v5`
- `refinements/2026-07-03-V5ImplementationAuthorizationPacket/`
  - contains the final implementation-authorization packet
  - names exact future `protocols/v5` file inventory, source paths,
    selector/guide insertions, target fingerprint values, link/path checks,
    implementation checklist, and stop conditions
  - received seven-role validation
  - found and repaired blockers around source-path anchoring, exact edits,
    fingerprint values, implementation checklist, and action-owner labels
  - targeted recheck from affected roles returned positive
  - consensus synthesis returns `ready_for_protocols_v5_implementation`
  - authorizes only a later implementation move under the exact packet
    envelope
  - still does not create `protocols/v5`

## Open Questions

1. Did the later implementation preserve the exact packet envelope?
2. Did link/path checks pass after `protocols/v5` creation?
3. Did any implementation stop condition fire?

## Next Recorded Move

Create `protocols/v5` using the repaired implementation-authorization packet,
or stop and return to the authorization basin if any packet stop condition
fires. Current readiness state is `ready_for_protocols_v5_implementation`, but
`protocols/v5` is still not created.
