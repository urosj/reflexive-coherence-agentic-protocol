# Artifact: Sidecar Implementation Checklist

**Agent:** Qingxu
**Date:** 2026-05-12
**Status:** Checklist validated with tightenings applied
**Aspect:** Artifact
**Scope:** Operational checklist for implementing or auditing an LGRC-style protocol-activity sidecar.
**Depends on:** `proposal:proposal-sidecar-implementation-spec-plan-qingxu`

## Purpose

This checklist turns the spec proposal into a followable procedure. It is written for future agents that need to construct a sidecar without drifting into runtime overclaim, ranking, dashboarding, or authority replacement.

## Artifact

## Preflight

- Confirm the source basin has a replay problem that current surfaces do not already solve.
- If the only question is current budget allocation, use `show-budget` and stop.
- If the latest README plus latest interpretation fully answer the question, do not build a sidecar.
- Confirm all source backlinks can be project-relative.
- Confirm the sidecar will be read-only relative to the source basin.
- Confirm the sidecar will not claim PyGRC runtime execution.

## Source Packet Checklist

- State the concrete user question the sidecar answers.
- Record the target basin path.
- Link the target `README.md`.
- Link `basin-fingerprint.json`.
- Link `artifact-space/graph.json`.
- Link `artifact-space/index.md`.
- Link decisive proposals.
- Link decisive validations.
- Link decisive interpretations.
- Link relevant implementations.
- Link relevant child or descendant README files.
- Record the exact `show-budget` command if the target basin is v0.3.

## Authority Checklist

- Mark `graph.json` as structural authority.
- Mark interpretation artifacts as semantic authority for verdicts.
- Mark budget values as diagnostic activity traces only.
- Mark artifact weights as local reading guidance only.
- Mark replay events as non-authoritative reconstruction.
- Mark phenomenology labels as explanatory, source-grounded labels.
- Include `not_runtime_claim`.
- Include `not_ranking_signal`.

## Event Checklist

For each event, fill:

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

Before accepting the event set, confirm it includes:

- origin/proposal event;
- activation/allocation event if ledger state matters;
- validation pressure event;
- interpretation or closure event;
- graph-active non-reinforcement path;
- inactive/null/rejected/low-activity retained path when present;
- blocked misuse or near-closure risk;
- final current state event.

Ordering rule:

- Use source order or causal order by default.
- Do not sort by budget, weight, event count, activity, or recency by default.
- If a diagnostic question explicitly requires one of those sorts, label it as non-ranking and preserve authority notes.

## Comparison Checklist

- Compare sidecar value against `graph.json`.
- Compare sidecar value against `show-budget`.
- Compare sidecar value against artifact weights.
- Compare sidecar value against interpretation artifacts.
- State explicitly where the sidecar loses.
- State explicitly where the sidecar adds value.

## BDD Checklist

- Long-gap re-entry:
  - Can a returning actor reconstruct how the state became current?
- Implementation drift recovery:
  - Does the sidecar identify stale or too-broad implementation paths?
- Handoff coordination cost:
  - Does the sidecar produce a smaller minimum verification set?
- Anti-ranking drift control:
  - Does it block activity, budget, weight, or event count from becoming merit?
- LGRC boundary audit:
  - Is every LGRC term bounded as replay vocabulary, not runtime state?
- Show-budget wins control:
  - Does the sidecar refuse to compete with `show-budget` for current allocation?

## Failure Checklist

Reject or redesign the sidecar if:

- it has unsourced events;
- any event lacks `authority_note`;
- any event lacks `phenomenology_rationale`;
- budget or weight language reads like rank, truth, or merit;
- the replay hides null, inactive, or rejected paths that matter;
- the sidecar requires more reading than the current v0.3 stack for the same task;
- it duplicates README or interpretation prose without adding causal replay value;
- it implies PyGRC runtime execution without runtime evidence;
- it creates automatic routing or dashboard pressure.
- it defaults to sorting by budget, weight, event count, activity, or recency.

## Completion Checklist

- Add the sidecar artifact through `rc-basins-cli`.
- Set a local artifact weight after the artifact exists.
- Add an iteration note.
- Run `validate-structure --validate-all`.
- Run `protocol_lint.py`.
- Record whether the sidecar is:
  - `pass locally`;
  - `mixed`;
  - `fail`;
  - `unnecessary because existing surfaces are better`.
