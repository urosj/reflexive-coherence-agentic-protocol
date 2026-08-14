# V5 Promotion Evidence

**Specification state:** targeted-closure candidate; focused UX, Engineering,
and Research rechecks pending  
**Repository install state:** `protocols/v5` is not installed  
**Target post-promotion state:** promoted experimental protocol pocket  
**Current evidence ceiling:** supports specification repair and a later
experimental installation decision; not default, mature, generalized-safety,
or executable-conformance evidence

Promotion must update the repository-install field atomically with
`protocols/v5` creation and every owning status surface. Candidate metadata is
not evidence that installation has occurred.

## Evidence Types

Use these labels:

```text
simulated_role_lens
comparative_design_fit
low_context_agent_replay
selector_entry_approval
designed_boundary_example
externally_observed_guided_human
live_guided_human
human_maintainer_review
public_wording_review
independent_specification_validation
steward_authorization
```

Evidence class does not determine strength by itself. Every claim must also
name its actor/governance relation, scenario count, source pointer, and
observation limit. Review and authorization are decisions, not empirical
observations. Designed examples and scripted replay do not establish live
robustness.

## Current Evidence Map

| Gate | Current bounded state | Evidence classification | What is not established / next check |
| --- | --- | --- | --- |
| Gate A: protocol identity | Reviewed and retained for the specification candidate | Comparative design fit, role review, public wording review, and steward authorization | Does not establish default status or empirical effectiveness; recheck if identity or selector wording changes. |
| Gate B: minimal surface | Assembly verified for seven files | Hash/inventory checks plus independent same-repository specification review | Does not establish usability or executable conformance; keep the inventory bounded. |
| Gate C: first-action learnability | Bounded support only | Scripted low-context/first-session replay, selector review, and one live same-steward session | No independent observer or cross-context sample; generalized learnability is not established. |
| Gate D: transition and record invariants | V2 targeted revalidation completed; V3 closes the remaining fixture, value, and postcondition seams | Prior scripted action-value replay plus five-lens specification review and targeted V2 revalidation | Focused UX and Engineering closure checks remain; executable conformance is not established. |
| Gate E: boundary and safety behavior | Designed and replayed, not empirically robust | Designed examples, scripted boundary/pressure replay, and limited same-steward live evidence | Refusal, hidden context, pressure, high stakes, and cross-runner handoff lack broad live observation; mature safety is not established. |
| Gate F: public wording and claim ceiling | Prior wording reviewed; current candidate wording requires public review | Public wording review and independent specification validation | Stronger public, maturity, safety, or executable claims require new evidence and review. |
| Gate G: repository rollout and selector entry | Historically authorized but not performed; promotion envelope is stale | Selector replay/approval and steward authorization | Current public/status surfaces require a fresh atomic promotion bundle; installation is not established. |
| Gate H: evidence strength and decision separation | Evidence classes are explicit; V2 targeted revalidation yielded two accepts and three bounded-repair verdicts | One live same-steward session, scripted replays, reviewer decisions, steward authorization, first-round reports, and targeted V2 revalidation | No independently governed uptake, generalized reliability, or cross-context live proof; focused V3 closure rechecks remain. |

## Evidence Source Index

All pointers are repository-relative. The strongest claim supported is bounded
by the stated limit, not by the most optimistic artifact title.

| Evidence | Class / governance | Scenarios | Source pointer | Observation limit |
| --- | --- | ---: | --- | --- |
| First-session pickup | `low_context_agent_replay` / same repository | 1 scripted trace | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/artifact-space/validation-v5-candidate-first-session-replay-learning-facilitator.md` | Agent replay, not independent human observation. |
| Selector entry | `low_context_agent_replay` plus `selector_entry_approval` | 1 scripted path plus review | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/artifact-space/validation-v5-candidate-selector-entry-replay-minimum-agent-runner.md`; `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/artifact-space/validation-v5-candidate-selector-entry-approval-user-supplied-review.md` | Successful replay and approval, not generalized discoverability. |
| Prior transition coverage | `low_context_agent_replay` / same repository | Six action values | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/artifact-space/validation-v5-candidate-transition-coverage-replay-invariant-math.md` | Covered actions, not every route/action/owner combination; superseded for v2 until rechecked. |
| Boundary and pressure behavior | `low_context_agent_replay` plus `designed_boundary_example` | 8 prior scripted replay cases: 4 boundary + 4 pressure; 17 V2 designed fixture sections | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/artifact-space/validation-v5-candidate-boundary-behavior-replay-field-sociologist.md`; `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/artifact-space/validation-v5-candidate-pressure-behavior-replay-field-sociologist.md`; `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/specification-candidate-v2/protocols/v5/boundary-examples.md` | Prior cases are scripted; V2 fixtures are designed and not yet live-replayed; neither establishes broad live robustness. |
| Public wording | `public_wording_review` / user-supplied review | 1 candidate wording set | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/artifact-space/validation-v5-candidate-public-wording-review-user-supplied-review.md` | Prior wording only; current candidate wording requires public review. |
| Live guided-human use | `live_guided_human` / same steward | 1 farm session | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/refinements/2026-07-03-V5CandidateLiveGuidedHumanFarmSession/artifact-space/artifact-v5-live-guided-human-farm-session-conversation-record.md`; `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/refinements/2026-07-03-V5CandidateLiveGuidedHumanFarmSession/artifact-space/implementation-v5-live-guided-human-farm-session-trace-codex.md`; `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ExperimentLocalCandidateDraft/refinements/2026-07-03-V5CandidateLiveGuidedHumanFarmSession/artifact-space/interpretation-v5-live-guided-human-farm-session-synthesis-consensus-steward.md` | One same-steward session, reconstructed trace, no independent observer; exposed a handoff ambiguity. |
| Installation authorization | `steward_authorization` | 1 decision packet | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/artifact-space/interpretation-v5-implementation-authorization-packet-seven-role-synthesis-consensus-steward.md` | Authorizes document installation under a bounded envelope; does not observe behavior or authorize executable software. |
| V2 repair requirement | `independent_specification_validation` / five same-repository role lenses | 5 reports synthesized | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/artifact-space/interpretation-v5-protocol-specification-five-lens-repair-synthesis-codex.md` | Synthesis records unanimous `accept_after_bounded_repair` and depends on all five reports; targeted revalidation of v2 remains pending. |
| V2 targeted revalidation | `independent_specification_validation` / five same-repository role lenses | 5 targeted reports: 2 accept + 3 bounded-repair | `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/refinements/2026-07-03-V5PromotionReadiness/refinements/2026-07-03-V5ImplementationAuthorizationPacket/refinements/2026-08-15-V5ProtocolSpecificationCandidate/artifact-space/interpretation-v5-protocol-specification-v2-targeted-revalidation-synthesis-codex.md` | No lens rejected or conceptually reopened V5; focused V3 closure checks remain and no public or executable claim follows. |

## Evidence Observations And Decisions

- Experiment-local packet accepted after seven-role validation and repair.
- Bounded hardening accepted for boundary examples, one-page runner card, and
  enum coverage.
- Guided human-content simulation accepted only as mixed-positive simulated
  evidence.
- Scaffold bootstrapping self-review accepted as bounded process evidence.
- RCD Agentic Guide fit accepted as comparative design-fit evidence with no
  inexpressible essential guide gap.
- Candidate-surface review and scripted replay supported selector entry, first
  session, boundary behavior, pressure behavior, action-value coverage, and
  invalid enum rejection at their stated limits.
- Public wording review accepted the prior selector wording and README claim
  ceiling after small repair; v2 wording is not yet rechecked.
- Selector-entry approval recorded one successful path from selector wording to
  runner card to one bounded first move.
- Five independent same-repository specification lenses unanimously required a
  bounded v2 repair; their agreement supports continuation, not acceptance of
  the unrepaired candidate.
- Targeted V2 revalidation returned two accepts and three narrowly bounded
  repair verdicts; it supports the V3 closure repair, not stable promotion.

## Future Evidence And Maintenance

- additional live sessions across different work and runner contexts;
- maintenance ownership and update triggers;
- selector and guide-surface drift review;
- periodic link/path and evidence-status checks;
- new review before any default, mature, replacement, or stronger safety claim.

Within the historical authorization envelope, maintenance/drift ownership and
another live or independent session were removed as pre-installation blockers
by maintainer/steward decision. That decision adds no evidence and does not
waive focused V3 closure rechecks or the fresh atomic promotion review. These
items remain future refinement and upkeep concerns.

## Public Wording Review Update

User-supplied public wording review accepted the candidate selector wording and
README claim ceiling after two small repairs:

- selector wording: `decide` -> `pick`;
- README: add a plain-language warning line before metadata.

This satisfied review of the prior bounded wording. It does not validate the
current candidate wording, establish repository installation, or establish
default status, mature safety proof, or replacement authority.

## Selector-Entry Approval Update

User-supplied selector-entry approval accepts the experiment-local replay path:

```text
candidate selector wording -> candidate runner card -> one bounded first move
```

This approval records one successful low-context replay from selector wording
to `runner-card.md` and one bounded first move without taxonomy knowledge or
basin history. It does not establish generalized discoverability. Repository
document installation was authorized separately by the interpretation
historically named the implementation-authorization interpretation.

## Maintenance And Live-Session Gating Update

The steward decision removed maintenance/drift ownership and another live
session as blockers within the historical document-installation envelope. It
did not add behavioral evidence, prove maintenance readiness, or perform the
installation. That envelope must be refreshed against current repository
surfaces before promotion.

Future live sessions and maintenance refinements remain expected, but they are
not pre-installation gates.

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

After protocol-document installation, if authorized, track:

- owner or maintainer role;
- update triggers;
- selector drift review;
- guide-surface drift review;
- link/path check cadence;
- evidence-status refresh cadence;
- how stale or contradicted evidence blocks promotion;
- where maintenance decisions are recorded.

## Promotion Decision Record

The historical readiness interpretation returned:

```text
ready_for_protocols_v5_implementation
```

Here, `implementation` meant installation of a seven-file Markdown/JSON
protocol pocket, not executable software. The decision did not perform that
installation, and its public-surface envelope is now stale. A later promotion
must refresh the atomic bundle, including current selector/status surfaces.
Any broader rollout, stronger claim, or change of default remains a new
decision.
