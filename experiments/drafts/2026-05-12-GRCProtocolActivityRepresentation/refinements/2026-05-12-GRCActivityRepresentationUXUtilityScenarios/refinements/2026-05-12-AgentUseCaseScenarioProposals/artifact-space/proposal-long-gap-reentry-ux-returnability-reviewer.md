# Proposal: Long Gap Reentry

**Agent:** UX Returnability Reviewer
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Proposal
**Scope:** Agent-owned use case for long-gap re-entry with fewer arbitrary file reads.
**Depends on:** `proposal-agent-use-case-scenario-exercise-qingxu.md`

## Purpose

Propose a bounded UX returnability use case for the read-only LGRC-style activity sidecar. The use case tests whether a returning agent can re-enter a complex basin after a long gap with fewer arbitrary file reads while preserving v0.3 authority boundaries.

## PROPOSAL

### Agent problem

As a UX Returnability Reviewer, my recurring problem is not identifying which basin has budget or which artifact has current semantic authority. Current v0.3 surfaces already do that reasonably well. The hard problem is reconstructing how the basin arrived at its current state after a long gap without reading files in a mostly arbitrary order.

The specific failure mode is file-hopping: I read the README, fingerprint, graph, budget view, several validations, an interpretation, then a retrospective, but I still have to infer which pressure created which repair, which mixed signal was resolved, and which branch became implementation-relevant.

### Actor

Returning reviewer after a long context gap, especially a reviewer responsible for evaluating whether a continuation is returnable, not merely structurally valid.

### Current v0.3 baseline

The baseline entry path is:

- read `README.md` and `basin-fingerprint.json` for basin purpose and current state;
- inspect `show-budget` for current allocation and child-basin attention;
- inspect `artifact-space/graph.json` or `artifact-space/index.md` for artifacts and relations;
- read the latest interpretation artifacts for accepted semantic state;
- manually follow validations, retrospectives, and child refinements to reconstruct how the current state became accepted.

This is sufficient for structural authority, allocation visibility, and accepted semantic result. It is weaker for causal replay: why this interpretation happened, which blocker it resolved, and which prior mixed signal is still relevant.

### Desired sidecar behavior

The read-only LGRC-style sidecar should provide a compact causal replay trace for re-entry. It should show the activity path from initial proposal through validation pressure, refinement creation, repair or constraint addition, and later interpretation.

The sidecar should not choose the next artifact, rank artifacts, replace `show-budget`, or claim authority over basin state. It should answer a narrower question:

`What sequence of source-backed events explains why this basin is in its current accepted or blocked state?`

Each replay event should include:

- source artifact backlink;
- event kind;
- phenomenology role;
- authority note;
- optional budget or weight hint, explicitly diagnostic only;
- whether the event resolved, preserved, or introduced a pressure.

### BDD sketch

**Scenario: long-gap re-entry into a basin with mixed signals resolved through refinement**

Given a returning reviewer enters a v0.3 basin after several weeks without context,
And the basin contains a proposal, mixed validations, one or more child refinements, and a later interpretation,
When the reviewer opens the sidecar replay for the basin,
Then the reviewer sees a compact event path showing the proposal, the mixed validation pressure, the refinement opened to resolve that pressure, the refinement result, and the interpretation that changed the basin state.

And each event links to the source artifact that justifies it.
And each event marks whether it is structural authority, semantic interpretation, budget/weight diagnostic evidence, or replay evidence.
And at least one event preserves an unresolved or low-activity pressure if it remains relevant.

### Observable output

The sidecar should produce a small ordered replay section, for example:

```text
1. proposal-opened -> source: proposal-...
   role: bounded probe
   authority: semantic proposal only

2. validation-pressure -> source: validation-...
   role: boundary test
   pressure: sidecar utility unproven

3. refinement-opened -> source: child basin README / graph relation
   role: compatible continuation
   reason: resolve UX utility gap before implementation

4. interpretation-settled -> source: interpretation-...
   role: interpretive commitment
   result: implementation remains paused until concrete scenarios exist
```

The actual sidecar may use markdown, JSON, or a generated table, but it must stay compact enough to be read before opening the source artifacts.

### Required source backlinks

The sidecar replay must link every event to at least one of:

- proposal artifact;
- validation artifact;
- interpretation artifact;
- retrospective artifact;
- child refinement README or graph relation;
- budget transfer or weight update recorded by v0.3 surfaces;
- source packet or mapping-design artifact when the replay depends on external conceptual context.

No event should be accepted if it cannot be traced back to a source artifact or graph relation.

### Pass condition

This proposal passes if a returning reviewer can use the sidecar to identify the relevant reading path and current unresolved pressure before reading the full artifact set.

Operationally, the sidecar succeeds if it lets the reviewer answer these questions with fewer arbitrary reads than current v0.3 alone:

- Why is implementation paused or allowed?
- Which validation pressure caused the latest refinement?
- Which interpretation currently governs the next move?
- Which low-activity or unresolved branch should not be forgotten?

The sidecar does not need to reduce total reading to zero. It only needs to make the first reading path non-arbitrary and source-backed.

### Fail condition

This proposal fails if the sidecar:

- duplicates `show-budget` without explaining causal history;
- requires reading more files than the current v0.3 baseline before becoming useful;
- hides low-activity or null-result branches that remain semantically important;
- implies that more events, higher budget, higher weight, or denser graph activity means greater merit;
- produces replay entries without source backlinks;
- becomes a second authority surface that must be reconciled against `graph.json` or interpretation artifacts.

### Rejected misuse

This use case explicitly rejects:

- ranking artifacts, basins, agents, or continuations;
- dashboarding or activity heatmaps as a substitute for interpretation;
- automatic routing or automatic "read this next" commands;
- treating sidecar event mass, centrality, route density, budget, or weight as merit;
- replacing `graph.json`, `show-budget`, artifact weights, or interpretation artifacts;
- direct PyGRC runtime integration before the read-only sidecar proves returnability utility.

### Proposal verdict

This is a strong candidate scenario for the concrete BDD set because it targets a known returnability gap that current v0.3 does not fully solve: reconstructing causal path after a long gap. It should proceed to cross-validation, but only as a read-only replay scenario with explicit source backlinks and anti-ranking boundaries.

## Validation state

- implementation links:
- positive validation links:
- contradictory validation links:
- current acceptance state: open
