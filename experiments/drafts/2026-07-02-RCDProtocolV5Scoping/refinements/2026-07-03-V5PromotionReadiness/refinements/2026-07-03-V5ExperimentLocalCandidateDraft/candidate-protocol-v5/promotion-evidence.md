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
selector_entry_approval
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
| Gate A: protocol identity | satisfied for promotion planning; not promotion-complete | Packet, readiness gates, and this candidate say placement/routing/cultivation, not replacement. Public wording review preserves non-replacement. | Final promotion decision and stable installation authorization. |
| Gate B: minimal surface | satisfied for promotion planning; not promotion-complete | Candidate file set exists here and targeted validation/replay found no blocker repair. | Stable installation authorization and link/path checks. |
| Gate C: first-action learnability | selector-entry path approved for experiment-local replay; not promotion-complete | Runner card, low-context replay, first-session replay, public wording repair, selector-entry approval review, and prior live guided-human trace. | Stable installation authorization. |
| Gate D: transition and record invariants | satisfied for promotion planning; not promotion-complete | Closed route/action enums, record floor, transition coverage replay, and invalid enum rejection. | Stable installation authorization and any later implementation checks. |
| Gate E: boundary and safety behavior | satisfied for promotion planning; not promotion-complete | Boundary behavior replay, pressure behavior replay, hard-stop/redirect/handoff history, boundary examples, and prior live guided-human trace. | Future live sessions may refine behavior but are not required before current implementation authorization. |
| Gate F: public-evidence and institutional claim ceiling | public wording satisfied after small repair; not promotion-complete | Claim ceilings are explicit in candidate files, and public wording review accepted the selector/README ceiling after repair. | Final promotion decision still requires stable installation authorization. |
| Gate G: repository rollout and selector entry | selector-entry replay path approved; rollout not satisfied | Candidate files exist in experiment area only; selector wording review found low default-protocol risk; selector-entry replay path is approved. | Exact selector diffs, link/path checks, and stable selector installation approval. |
| Gate H: evidence strength and decision separation | satisfied for current implementation-authorization planning; not final public proof | Evidence labels separate role/design fit from promotion evidence; human/maintainer review, public wording review, selector-entry approval, and live guided-human trace exist in the readiness chain. | Future live sessions and maintenance refinements continue after implementation if authorized. |

## Accepted Draftability Evidence

- Experiment-local packet accepted after seven-role validation and repair.
- Bounded hardening accepted for boundary examples, one-page runner card, and
  enum coverage.
- Guided human-content simulation accepted only as mixed-positive simulated
  evidence.
- Scaffold bootstrapping self-review accepted as bounded process evidence.
- RCD Agentic Guide fit accepted as comparative design-fit evidence with no
  inexpressible essential guide gap.
- Candidate-surface validation and replay accepted for selector entry, first
  session, boundary behavior, pressure behavior, transition coverage, and
  invalid enum rejection.
- Public wording review accepted the selector wording and README claim ceiling
  after small repair.
- Selector-entry approval accepted the path from repaired selector wording to
  runner card to one bounded first move.

## Still Missing

- Stable selector installation approval and exact selector diffs.
- Link/path checks for any future promoted file locations.

Maintenance/drift ownership and another live or independent session are no
longer pre-implementation blockers by maintainer/steward decision. They remain
future refinement and upkeep concerns.

## Public Wording Review Update

User-supplied public wording review accepted the candidate selector wording and
README claim ceiling after two small repairs:

- selector wording: `decide` -> `pick`;
- README: add a plain-language warning line before metadata.

This satisfies public wording review for promotion planning. It does not approve
stable selector installation, assign maintenance ownership, authorize
`protocols/v5`, or change the experiment-local claim ceiling.

## Selector-Entry Approval Update

User-supplied selector-entry approval accepts the experiment-local replay path:

```text
candidate selector wording -> candidate runner card -> one bounded first move
```

This approval verifies that a low-context runner can match the selector wording,
reach `runner-card.md`, identify the first move, and act without taxonomy
knowledge or basin history. It does not approve stable selector installation,
exact repository diffs, maintenance ownership, or `protocols/v5` creation.

## Maintenance And Live-Session Gating Update

User-supplied gating decision says maintenance/drift ownership should not block
current implementation authorization, and another live session is not required
before the current decision because the prior live guided-human farm session
passed for its intended evidence role.

Future live sessions and maintenance refinements remain expected, but they are
not pre-implementation gates.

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

## Maintenance And Drift Notes

After implementation, if authorized, track:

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

Packet acceptance, candidate draft acceptance, replay success, human review,
public wording review, or selector-entry replay-path approval alone is not
enough. Promotion still requires stable selector installation approval and
exact diffs plus a separate implementation-authorization decision.
