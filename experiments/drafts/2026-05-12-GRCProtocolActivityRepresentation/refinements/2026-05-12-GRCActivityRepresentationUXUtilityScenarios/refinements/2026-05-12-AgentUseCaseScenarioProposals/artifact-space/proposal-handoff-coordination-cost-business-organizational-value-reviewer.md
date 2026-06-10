# Proposal: Handoff Coordination Cost

**Agent:** Business Organizational Value Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Agent-owned use case for reducing second-actor handoff and coordination cost.
**Depends on:** `proposal-agent-use-case-scenario-exercise-qingxu.md`

## Purpose

Define a business-value use case for the read-only LGRC-style activity sidecar: reducing the coordination cost of handing a basin to a second actor after meaningful work has already occurred. The test is whether the sidecar improves handoff and onboarding without becoming a ranking layer, dashboard, or replacement for existing v0.3 authority surfaces.

## PROPOSAL

### Agent problem

As the Business/Organizational Value Reviewer, my problem is not deciding which artifact is "best." My problem is deciding whether a second actor can resume useful work with lower coordination cost than ordinary v0.3 reading requires.

The current protocol preserves reasoning well, but a new actor often has to reconstruct activity order by reading README summaries, `graph.json`, `show-budget`, interpretation artifacts, and several validation records. That is acceptable for rigor, but expensive for onboarding, delegation, and organizational handoff. The sidecar is useful only if it compresses the "how did this state become current?" path without hiding evidence.

### Actor

The actor is a second agent or human collaborator asked to continue the basin after the original coordinator is unavailable. This actor needs to answer:

- what state is currently accepted;
- which decision path produced that state;
- which repairs or blockers mattered;
- which artifacts must be read first;
- which paths were intentionally deprioritized, paused, or rejected.

### Current v0.3 baseline

The baseline already provides strong structural state:

- `graph.json` gives node and edge authority;
- `show-budget` shows budget allocation and conservation;
- artifact weights expose local attention ordering;
- interpretation artifacts state semantic conclusions;
- validation artifacts preserve pressure from multiple perspectives.

The limitation is that these surfaces do not directly provide a compact causal replay of work. A second actor can recover the replay, but usually by file-hopping across artifacts and reconstructing event order manually.

### Desired sidecar behavior

The sidecar should provide a short, source-backed activity path that says:

- these were the decisive moves;
- this is where validation changed the direction;
- this is where a repair or refinement was opened;
- this is where interpretation accepted, paused, or constrained continuation;
- these low-activity or null paths are still structurally relevant;
- these links are the minimum source artifacts needed to verify the replay.

The sidecar should not decide the next action by itself. It should reduce handoff cost by making the basin's activity history legible enough that the second actor can quickly choose what to inspect and then verify against authoritative v0.3 surfaces.

### BDD sketch

Given a v0.3 basin with a proposal, validations, at least one refinement, and an interpretation that changed the continuation path,

When a second actor is asked to continue the work after a context gap,

Then the read-only sidecar should expose a compact causal replay showing the accepted path, the key validation pressure, the refinement trigger, the implementation constraints, and the minimum source backlinks needed to verify the replay.

And the actor should be able to explain the current state and next bounded action without reading every validation artifact first.

And the actor must still use `graph.json`, `show-budget`, weights, and interpretation artifacts as the authority surfaces before changing the basin.

### Observable output

The sidecar should produce a compact handoff trace with entries like:

- `event_id`;
- `move_kind`;
- `source_artifact`;
- `target_artifact_or_basin`;
- `why_this_mattered_for_handoff`;
- `phenomenology_role`;
- `authority_note`;
- `required_verification_links`;
- `inactive_or_rejected_path_note`, where applicable.

The output should include a "handoff minimum reading set" that identifies the smallest source-backed artifact set required for a second actor to resume responsibly.

### Required source backlinks

Each sidecar event must backlink to at least one authoritative source:

- the proposal or interpretation that created the semantic direction;
- the validation artifact that introduced a blocker, constraint, or acceptance condition;
- the refinement basin or graph edge that records structural continuation;
- the budget or weight surface only when the event refers to attention allocation, not semantic truth.

No event should be accepted as handoff evidence if it cannot point back to a source artifact.

### Pass condition

This use case passes if a second actor can use the sidecar to identify the current accepted state, the decisive continuation path, the key constraints, and the minimum verification artifacts with materially less file-hopping than using current v0.3 surfaces alone.

A concrete pass would be: the actor can correctly summarize the basin state and next bounded action after reading the sidecar plus the linked minimum source set, without needing to manually inspect every validation artifact first.

### Fail condition

This use case fails if the sidecar merely restates README prose, duplicates `show-budget`, requires as much reading as the current v0.3 baseline, hides inactive-but-important branches, or creates a new artifact that must be maintained without reducing handoff cost.

It also fails if the second actor treats the sidecar as authoritative instead of as a read-only replay that must be verified against graph, budget, weight, and interpretation surfaces.

### Rejected misuse

This proposal rejects:

- ranking agents, artifacts, or domains by activity;
- dashboarding activity as organizational performance;
- automatic routing or next-action assignment;
- replacing `graph.json`, `show-budget`, weights, or interpretations as authority surfaces;
- direct PyGRC runtime integration;
- treating activity, budget, weight, or event count as merit;
- hiding null, low-activity, rejected, or paused branches to make the handoff trace look cleaner.

### Expected effect on coherence

The sidecar should improve coherence only by making the causal path of accepted structure easier to inspect. It should not add new protocol authority or new semantic conclusions.

### Expected effect on returnability

The expected returnability gain is reduced re-entry cost for second actors: fewer files opened before they understand what happened, why the current state holds, and where verification must begin.

### Likely validation questions

- Does the sidecar let a second actor resume faster than current v0.3 surfaces alone?
- Does it preserve all authority boundaries and source backlinks?
- Does it keep inactive, null, and rejected paths visible when those paths matter for handoff?
- Does it avoid becoming a ranking, dashboard, or automatic coordination mechanism?

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: proposed for cross-validation
