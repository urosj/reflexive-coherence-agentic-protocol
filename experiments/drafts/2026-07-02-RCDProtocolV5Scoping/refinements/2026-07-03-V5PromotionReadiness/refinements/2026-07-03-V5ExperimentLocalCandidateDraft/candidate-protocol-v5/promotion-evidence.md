# V5 Promotion Evidence

**Status:** experiment-local evidence ledger  
**Current ceiling:** draftable but not promotable  
**Protocol install state:** `protocols/v5` not created

## Evidence Types

Use these labels:

```text
simulated_role_lens
comparative_design_fit
low_context_agent_replay
externally_observed_guided_human
live_guided_human
human_maintainer_review
public_wording_review
```

Only the later evidence types can support promotion. Design fit and role-lens
agreement can support draftability, not publication.

## Current Evidence Map

| Gate | Current state | Evidence | Missing before promotion |
| --- | --- | --- | --- |
| Gate A: protocol identity | partially satisfied | Packet, readiness gates, and this candidate say placement/routing/cultivation, not replacement. | Selector-facing wording review. |
| Gate B: minimal surface | partially satisfied | Candidate file set exists here. | Validation that file set is sufficient and not too heavy. |
| Gate C: first-action learnability | not satisfied for promotion | Runner card and prior low-context prototype work. | Selector-to-runner-card replay, first-session learner trace, live or externally observed guided-human evidence. |
| Gate D: transition and record invariants | partially satisfied | Closed route/action enums and record floor are drafted. | Replay over all `next_allowed_action` values and invalid enum rejection. |
| Gate E: boundary and safety behavior | not satisfied for promotion | Boundary examples are drafted. | Observed replay for refusal, redirect, hidden context, handoff, closure, escalation, and pressure. |
| Gate F: public-evidence and institutional claim ceiling | public wording satisfied after small repair; not promotion-complete | Claim ceilings are explicit in candidate files, and public wording review accepted the selector/README ceiling after repair. | Final promotion decision still requires stable installation authorization and ownership. |
| Gate G: repository rollout and selector entry | selector wording review satisfied; rollout not satisfied | Candidate files exist in experiment area only, selector wording review found low default-protocol risk, and selector-entry replay exists. | Exact selector diffs, link/path checks, ownership, drift checks, and stable selector installation approval. |
| Gate H: evidence strength and decision separation | partially satisfied | Evidence labels separate role/design fit from promotion evidence. | Independent validation, human/maintainer review, live or externally observed evidence. |

## Accepted Draftability Evidence

- Experiment-local packet accepted after seven-role validation and repair.
- Bounded hardening accepted for boundary examples, one-page runner card, and
  enum coverage.
- Guided human-content simulation accepted only as mixed-positive simulated
  evidence.
- Scaffold bootstrapping self-review accepted as bounded process evidence.
- RCD Agentic Guide fit accepted as comparative design-fit evidence with no
  inexpressible essential guide gap.

## Still Missing

- Selector-entry replay from candidate selector wording to `runner-card.md`.
- First-session learner trace from `runner-card.md` alone.
- Boundary behavior replay.
- Pressure behavior replay.
- Transition coverage replay for:
  - `ask_one`
  - `continue_light`
  - `preserve_only`
  - `handoff_only`
  - `escalate`
  - `closed`
- Invalid route/action rejection check.
- Maintenance owner and drift checklist.
- Live or externally observed guided-human evidence.

## Public Wording Review Update

User-supplied public wording review accepted the candidate selector wording and
README claim ceiling after two small repairs:

- selector wording: `decide` -> `pick`;
- README: add a plain-language warning line before metadata.

This satisfies public wording review for promotion planning. It does not approve
stable selector installation, assign maintenance ownership, authorize
`protocols/v5`, or change the experiment-local claim ceiling.

## Human Or Maintainer Review Checklist

Before any promotion move, review:

- public-facing claim ceiling;
- non-replacement of `v3` and `v4-elegant`;
- selector wording;
- refusal, redirect, hidden-context, and closure rights;
- authority-pressure handling;
- affected-party and cost-bearer representation;
- maintenance ownership and drift checks;
- evidence classification;
- whether evidence remains simulated, externally observed, or live.

## Maintenance And Drift Checklist

Before any promotion implementation move, define:

- owner or maintainer role;
- update triggers;
- selector drift review;
- guide-surface drift review;
- link/path check cadence;
- evidence-status refresh cadence;
- how stale or contradicted evidence blocks promotion;
- where maintenance decisions are recorded.

## Promotion Decision Rule

Do not create `protocols/v5` unless a later readiness interpretation explicitly
authorizes a separate implementation move.

Packet acceptance, candidate draft acceptance, replay success, or human review
alone is not enough. Promotion requires the accepted gate set, replay evidence,
human or maintainer review, and a separate promotion decision.
