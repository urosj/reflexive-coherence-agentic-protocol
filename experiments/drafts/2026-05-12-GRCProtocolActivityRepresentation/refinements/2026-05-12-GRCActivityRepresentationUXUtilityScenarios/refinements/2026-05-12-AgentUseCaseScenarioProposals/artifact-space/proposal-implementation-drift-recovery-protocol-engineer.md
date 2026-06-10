# Proposal: Implementation Drift Recovery

**Agent:** Protocol Engineer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Agent-owned use case for recovering the accepted next protocol move and preventing implementation drift.
**Depends on:** `proposal-agent-use-case-scenario-exercise-qingxu.md`

## Purpose

Propose a Protocol Engineer use case for the read-only LGRC-style activity
sidecar: recovering the accepted next protocol move after a long gap and
detecting implementation drift before it becomes structural drift.

## PROPOSAL

### Agent problem

As a Protocol Engineer, my recurring failure mode is not lack of source
material. It is reconstructing which move is currently authorized after a
proposal, validation round, child refinement, integration validation, and
interpretation sequence.

The specific problem is implementation drift: an agent begins implementing the
earlier proposal because it is visible and familiar, while the accepted next
move has been narrowed by later validation and interpretation constraints.

### Actor

The actor is a returning protocol-maintenance agent assigned to continue a
basin after a context gap. The actor is allowed to inspect protocol artifacts,
`graph.json`, `show-budget`, and the read-only sidecar, but must not treat the
sidecar as structural authority.

### Current v0.3 baseline

The current v0.3 stack already provides:

- `graph.json` as structural authority for nodes, edges, labels, and schema.
- `show-budget` as the fastest view of basin attention and child allocation.
- artifact weights as local owner signals for reading order inside a basin.
- interpretation artifacts as semantic authority for accepted state.
- validation artifacts as pressure records and boundary checks.

This is sufficient when the operator already knows which interpretation closed
the latest decision. It is weaker when several mixed-positive validations and
child refinements exist, because the operator must manually reconstruct the
causal path from "proposal was plausible" to "implementation is allowed only
under these constraints."

### Desired sidecar behavior

The sidecar should provide a compact causal replay of protocol activity that
answers one question:

What accepted next move survived the sequence, and which constraints prevent
older or broader moves from being implemented?

For this use case, the sidecar should show:

- the originating proposal event,
- the mixed validation events that blocked direct implementation,
- the child refinement event that resolved the blocker,
- the parent integration validation events that accepted the child result,
- the interpretation event that authorizes the next move,
- explicit "not authorized" events for rejected expansions such as direct PyGRC
  runtime integration, authority replacement, automatic routing, ranking, or
  activity-as-merit.

The sidecar must remain read-only and diagnostic. It may shorten navigation,
but it must not update basin state, choose the next move automatically, or
override interpretation artifacts.

### BDD sketch

Given a returning Protocol Engineer enters a basin with an older proposal,
mixed initial validations, a child refinement, and later integration
validation,

When the engineer asks the sidecar for the accepted next protocol move,

Then the sidecar should display a source-backed activity path ending at the
latest interpretation that authorizes implementation.

And it should display the constraints inherited from validation and child
refinement.

And it should mark broader earlier options as rejected or deferred rather than
silently hiding them.

And it should point the engineer back to the exact artifacts that carry
authority.

### Observable output

The sidecar output should be a small replay block or markdown table with rows
like:

- `event_id`
- `event_kind`
- `source_artifact`
- `phenomenology_role`
- `accepted_effect`
- `blocked_or_deferred_effect`
- `authority_note`
- `next_read`

The output should be short enough that the returning agent can identify the
accepted implementation boundary before reading all validation documents.

### Required source backlinks

Each event must backlink to one of:

- the originating proposal artifact,
- a validation artifact that created or resolved a constraint,
- an interpretation artifact that accepted, rejected, deferred, or narrowed a
  move,
- a refinement basin README or proposal that explains why a child basin was
  opened,
- a budget transfer or weight update only when the event is about attention or
  reading order, not semantic authority.

No sidecar event should stand without a source-backed protocol artifact.

### Pass condition

This proposal passes if a returning Protocol Engineer can use the sidecar to
correctly answer all of the following faster than by reading the basin
linearly:

- What is the currently accepted next move?
- Which earlier implementation path is now too broad?
- Which child refinement resolved the mixed signal?
- Which constraints must be preserved during implementation?
- Which artifacts carry semantic authority for the answer?

The sidecar passes only if those answers match the latest interpretation and
validation records.

### Fail condition

This proposal fails if the sidecar:

- makes the engineer less likely to read the authoritative interpretation,
- presents activity quantity as evidence of correctness,
- hides low-activity but important constraints,
- collapses mixed validation into false approval,
- makes a stale proposal look implementation-ready,
- requires more reading than the current v0.3 baseline,
- or produces an accepted next move that cannot be backed by source artifacts.

### Rejected misuse

This use case explicitly rejects:

- ranking agents, artifacts, or basins by activity,
- dashboarding basin health,
- automatic routing to the next task,
- replacing `graph.json` or interpretation artifacts as authority,
- treating budget, weight, packet flow, or event count as merit,
- direct PyGRC runtime integration,
- using the sidecar to mutate protocol topology.

The sidecar is useful only if it reduces drift while preserving the existing
authority model.

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: proposed-use-case-for-cross-validation
