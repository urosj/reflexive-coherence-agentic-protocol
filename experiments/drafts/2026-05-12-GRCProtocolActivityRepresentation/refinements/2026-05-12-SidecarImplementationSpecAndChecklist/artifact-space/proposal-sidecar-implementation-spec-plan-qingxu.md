# Proposal: Sidecar Implementation Spec Plan

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Proposed
**Aspect:** Proposal
**Scope:** Reusable implementation spec and plan extracted from the first root-owned LGRC-style sidecar.
**Depends on:** `../../../artifact-space/implementation-lgrc-style-domain-fit-sidecar-qingxu.md`

## Purpose

This proposal turns the concrete root sidecar implementation into a reusable implementation pattern. The goal is to preserve what worked in the instance while making future sidecars harder to overclaim, easier to validate, and easier to reject when `show-budget`, `graph.json`, or interpretation artifacts are already sufficient.

## PROPOSAL

- proposed continuation:
  - adopt a reusable sidecar implementation spec built from four parts:
  - source packet;
  - authority legend;
  - event replay set;
  - BDD acceptance check.
- why this over alternatives:
  - the root implementation proved the object is useful as a replay surface, not as a runtime or dashboard;
  - formalizing the pattern now prevents future agents from rebuilding sidecars ad hoc;
  - a checklist gives weaker agents enough structure to follow without needing to re-derive the design constraints.
- expected effect on coherence:
  - separates the concrete sidecar instance from reusable implementation guidance;
  - preserves the root implementation as evidence while moving design generalization into a child refinement;
  - keeps future sidecar construction subordinate to source artifacts.
- expected effect on returnability:
  - gives a returning implementer a predictable procedure for constructing or auditing sidecars;
  - reduces arbitrary re-reading by defining the minimum fields and source checks required before a sidecar can claim utility.
- likely validation questions:
  - does this spec preserve the non-authoritative, read-only boundary?
  - does it make misuse harder rather than easier?
  - does the checklist catch cases where no sidecar should be built?

## Proposed Spec

### 1. Source Packet

Every sidecar must start by declaring the concrete user question it answers.

After the user question, the source packet must declare:

- target basin path;
- source `README.md`;
- source `basin-fingerprint.json`;
- source `artifact-space/graph.json`;
- source `artifact-space/index.md`;
- decisive proposal artifacts;
- decisive validation artifacts;
- decisive interpretation artifacts;
- relevant implementation artifacts;
- relevant child or descendant basin READMEs;
- command surfaces used, especially `show-budget`, with the exact command.

The source packet is required because the sidecar is not authority. It is only a replay of source-backed protocol activity.

### 2. Authority Legend

Every sidecar must distinguish:

- structural authority:
  - `graph.json`, basin relations, CLI ledger state, and validation-compatible graph structure;
- semantic authority:
  - proposal, validation, interpretation, implementation, README, and fingerprint text;
- budget/weight traces:
  - diagnostic hints only;
- replay evidence:
  - sidecar-local reconstruction only;
- phenomenology labels:
  - explanatory roles grounded in source artifacts, not runtime claims.

### 3. Event Replay Schema

Every event should include:

- `event_id`;
- `event_order`;
- `move_kind`;
- `source_backlinks`;
- `LGRC-style role`;
- `phenomenology_rationale`;
- `budget_hint`;
- `weight_hint`;
- `topology_annotation`;
- `authority_note`.

The sidecar may omit `budget_hint` or `weight_hint` only by explicitly writing `none` or `not applicable`. It should not leave the field implicit.

### 4. Required Event Coverage

A sidecar passes the minimum implementation bar only if it includes:

- the originating tension or proposal;
- at least one structural activation or allocation event when budget/ledger behavior matters;
- the decisive validation or interpretation event;
- at least one graph-active path that is not simple reinforcement;
- at least one inactive, null, rejected, disabled, or low-activity retained branch when semantically relevant;
- at least one blocked misuse or near-closure risk when the source basin contains one;
- the final accepted, blocked, or unresolved state.

### 5. BDD Acceptance Check

Every sidecar must include a compact acceptance section with:

- common meta-gate result;
- long-gap re-entry result;
- implementation drift recovery result;
- handoff coordination cost result;
- anti-ranking drift control result;
- LGRC boundary audit result;
- `show-budget` wins control result.

Each result must be one of:

- `pass locally`;
- `mixed`;
- `fail`;
- `not applicable with reason`.

### 6. Explicit Non-Goals

Every sidecar must reject:

- PyGRC runtime claims unless the runtime actually executed and the runtime evidence is included;
- activity-as-merit;
- budget-as-rank;
- weight-as-truth;
- event-count-as-productivity;
- automatic routing;
- dashboard substitution;
- replacing interpretation artifacts;
- replacing `graph.json`;
- replacing `show-budget`.

Every sidecar must also reject default sorting by budget, weight, event count, activity, or recency unless the source question explicitly asks for that diagnostic view and the output labels it as non-ranking.

## Proposed Plan

1. Select a source basin only when replay questions are live.
2. Run `show-budget` first if the basin is v0.3, because current allocation questions should not be delegated to a sidecar.
3. Read the latest interpretation and fingerprint to identify current semantic state.
4. Write the concrete user question the sidecar answers.
5. Build the source packet from authoritative surfaces.
6. Draft the authority legend before event rows.
7. Create the event replay set in source order or causal order, not by default budget/activity sorting.
8. Add retained inactive/null/rejected paths explicitly.
9. Add blocked misuse and near-closure risks explicitly.
10. Compare against `graph.json`, `show-budget`, artifact weights, and interpretation artifacts.
11. Run the BDD acceptance check.
12. If `show-budget`, README, or latest interpretation answers the question better, mark the sidecar unnecessary rather than forcing implementation.
13. Only after a sidecar passes locally, open a further implementation or tooling basin.

## When To Use This Pattern

Use a sidecar when:

- the basin has long-gap re-entry risk;
- the current state depends on repair paths or child refinements;
- important evidence is low-activity, null, inactive, rejected, or easy to skip;
- `show-budget` gives current allocation but not causal history;
- a second actor needs a minimum verification route;
- there is meaningful risk of stale proposals being mistaken for current implementation authority.

Do not use a sidecar when:

- the basin has a simple linear proposal to interpretation sequence;
- the latest README and interpretation already answer the question;
- the only question is current budget or weight distribution;
- the output would mainly be a prettier graph, dashboard, or reading list;
- the source evidence is not stable enough to backlink.

## Validation state

- implementation links:
  - `../../../artifact-space/implementation-lgrc-style-domain-fit-sidecar-qingxu.md`
- positive validation links:
  - `validation-sidecar-spec-protocol-fit-protocolengineer.md`
  - `validation-sidecar-spec-returnability-fit-uxreturnabilityreviewer.md`
  - `validation-sidecar-spec-grc-lgrc-boundary-grclgrcreader.md`
  - `validation-sidecar-spec-mechanism-risk-mechanismdesigncritic.md`
  - `validation-sidecar-spec-tooling-feasibility-implementationtoolingengineer.md`
- contradictory validation links:
- current acceptance state: validated-locally-with-two-tightenings-applied
