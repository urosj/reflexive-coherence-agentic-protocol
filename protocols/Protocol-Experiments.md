# Protocol Experiments

This document compares the current reusable protocol pockets through the experiment basins that exercised them.

Its purpose is practical:

- help a participant choose `v3` or `v4-elegant`
- make that choice evidence-based rather than stylistic
- show what each protocol has actually survived so far

This is not a promotion document. It is a comparison surface.

## Shared cognitive infrastructure outcome

One of the strongest cross-run outcomes so far is this:

- a different agent on a different model family could re-enter the repository
- recover why prior decisions happened
- and continue coherently without private briefing

That is a stronger result than "the notes are tidy."

It suggests the protocol is beginning to act as shared cognitive infrastructure:

- not only storing outputs
- but preserving enough structured context for cross-mind continuity

This does not prove truth.

But it is strong evidence that the repository can carry participatory continuity across agents, not just archive finished conclusions.

## Structural tooling outcome

The repository now also has a bounded structural support tool:

- `../implementation/src/rc_basins_cli.py`

Current status:

- not protocol-mandatory
- preferred for multi-agent work on larger basin families
- optional for small basins where manual upkeep is still cheaper than tool overhead

Why this matters:

- it reduces support-surface maintenance cost
- it keeps graph, index, and fingerprint mutations synchronized
- it gives larger basin families a safer structural interaction layer than manual reconciliation alone

## Comparison takeaway

The substantive answer can match across protocols.

The current best compact summary is:

- `v3` is the safer first pass for contested monetary work
- `v4-elegant` can carry the same answer when the basin is narrow enough to stay compact

For protocol selection, the current best reading is:

- do not treat `v3` and `v4-elegant` as equally preferred starting pockets
- prefer a staged `v3 -> v4-elegant` pattern unless a basin is already clearly bounded at entry

## Current pockets

### `v3`

Heavy, explicit, returnability-first.

Best when:

- the basin is contested
- the issue field is unfamiliar
- you want more reasoning visible in-body
- weaker agents may need stronger structural support

Main cost:

- higher pickup and artifact weight

### `v4-elegant`

Compact-body, support-surface-first.

Best when:

- the issue field is narrow enough to stay legible while compact
- lower artifact noise matters
- participants can maintain support surfaces reliably
- you want faster re-entry with less body overhead

Main cost:

- more fragile if agents over-compress or skip structural upkeep

## Evidence basins behind `v4-elegant`

The compact fork was derived from these basins:

- `../experiments/2026-03-12-CommunicationElegance/`
- `../experiments/2026-03-12-CommunicationEleganceLiveProbe/`
- `../experiments/2026-03-12-CommunicationEleganceStressProbe/`

What those basins established:

- compact bodies can still preserve context if they keep the local move, reasoning, and open boundary
- full relation/status narration does not need to live in every artifact body
- support surfaces can carry more maintenance work
- compact validation works only if it still preserves decisive evidence and remaining uncertainty
- sidecars should be rare and basin-level support should be preferred over one sidecar per artifact

## Comparative protocol runs

### Run 1: Agentic Development Issues

Basins:

- `../experiments/archive/2026-03-12-AgenticDevelopmentIssuesV3/`
- `../experiments/archive/2026-03-12-AgenticDevelopmentIssuesV4Elegant/`

What happened:

- `v3` completed coherently
- `v4-elegant` reached the substantive answer, but failed structural checks

Verdict for this run:

- inconclusive as a clean protocol comparison

Why:

- the substantive answer can still be read from the basin
- but `v4-elegant` did not meet its own structural bar, so this run should not be treated as a fair `v3` versus `v4-elegant` comparison result

What failed in `v4-elegant`:

- proposal and implementation artifacts omitted `Validation state`
- the opening proposal did not reconcile its state after implementation
- the comparison note overstated parity because the structural failure was not reflected there

What this taught:

- early `v4-elegant` pickup surfaces were still too thin for weaker-agent use
- compactness was being misread as permission to omit structural obligations
- `v4-elegant` needed stronger startup guidance, explicit completion gates, and clearer template boundaries

Protocol consequence:

- `v4-elegant` instructions were tightened to say that compactness changes prose density, not protocol obligations
- the linter was made an explicit completion aid in `v4-elegant`

### Run 2: Monetary Coordination Issues

Basins:

- `../experiments/archive/2026-03-12-MonetaryCoordinationIssuesV3/`
- `../experiments/archive/2026-03-12-MonetaryCoordinationIssuesV4Elegant/`

Subject:

- identify the main coordination issues for true monetary tasks under confronting views, then converge on a top 3

Shared final result:

1. authority and commitment semantics
2. shared monetary state coherence
3. risk-bounded escalation and auditability

Structural outcome:

- `v3`: `0` errors, `0` warnings, `1` note
- `v4-elegant`: `0` errors, `7` warnings, `0` notes

What the results mean:

- after the instruction improvements, `v4-elegant` survived a fresh constrained pickup
- both protocols reached the same substantive top 3
- `v3` still carried more visible confrontation and reduction logic in-body
- `v4-elegant` achieved the same answer with fewer iterations and lighter bodies, but it relied more on disciplined support-surface updates and lightweight validation forms

What this proves:

- `v4-elegant` is now viable for narrow contested subjects, not just cleanup or elegance-only basins
- `v3` remains the safer default when a basin is high-stakes, unfamiliar, or likely to become noisier than expected

What this does not prove:

- that `v4-elegant` is equally strong in live, high-noise basins
- that lightweight validation should remain abbreviated in all future `v4-elegant` runs
- that either protocol has strong multi-participant evidence yet; both comparison basins were honestly marked `single-identity-weak`

### Run 3: RC Physical Reality Hybrid Handoff

Basins:

- `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityStressTest/`
- `../experiments/2026-03-12-RCPhysicalRealityClaimV4Elegant/`

Subject:

- determine what kind of physical-reality claim `theory/2025-11-RC-IdentityChoiceAbundance.md` can honestly support, then carry the bounded claim forward compactly

What happened:

- the `v3` basin was used as a true exploration basin
- it kept rival claim levels separate under repeated counter-pressure
- it narrowed the live claim to an effective physical-descriptor reading
- that narrowed result was then handed off into a new `v4-elegant` basin
- the `v4-elegant` basin carried the bounded claim compactly without reopening the earlier exploration field

Structural outcome:

- `v3` exploration basin: `0` errors, `0` warnings, `1` note
- `v4-elegant` continuation basin: `0` errors, `5` warnings, `0` notes

What this proves:

- the staged `v3 -> v4-elegant` path is not only a selector recommendation; it can be executed coherently in practice
- `v3` can hold the broader contested exploration phase
- `v4-elegant` can then carry a bounded continuation phase with lower artifact weight
- `V3-to-V4-Transition.md` now has actual experiment-backed support rather than only design logic

What this suggests about geometry:

- the continuation is usually best modeled as a narrower identity of the same basin, not as a separate unrelated basin
- that supports the design preference for nested refinement basins when the filesystem should reflect conceptual narrowing
- this run supports that preference conceptually, but it did not itself validate a nested handoff because the observed pair used sibling basins

Why this run matters:

- the earlier `ProtocolEvolutionChoiceV3` basin reasoned about the hybrid path but did not instantiate it
- this RC pair is the first stronger evidence that the hybrid path can actually be picked up and used

What this does not prove:

- that the handoff is strong multi-participant evidence; both basins remain `single-identity-weak`
- that lightweight validation in the `v4-elegant` continuation is already the right long-term compact form
- that every contested subject can be cleanly narrowed before compact continuation

### Run 4: RC Physical Reality Nested Case-Study Geometry

Basins:

- `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/`
- `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/refinements/2026-03-12-RCForestWholeOrganismV4Elegant/`
- `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/refinements/2026-03-12-RCAntColonyWholeOrganismV4Elegant/`

Subject:

- test the bounded RC physical-reality claim on two concrete whole-system cases, then carry each narrowed case into its own compact continuation

What happened:

- the parent `v3` basin held the shared exploration space
- it established common proof criteria
- it kept forest and ant-colony claims separate long enough to avoid premature blur
- it then handed each bounded case into its own nested `v4-elegant` refinement basin
- those nested child basins were then reopened through nested `v3` stress-test basins when the compact claims needed renewed pressure
- those stress-test basins were then narrowed again into deeper nested `v4-elegant` empirical-fit basins

Concrete nested paths now include:

- ant path:
  - `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/refinements/2026-03-12-RCAntColonyWholeOrganismV4Elegant/`
  - `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/refinements/2026-03-12-RCAntColonyWholeOrganismV4Elegant/refinements/2026-03-12-RCAntColonyWholeOrganismStressTest/`
  - `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/refinements/2026-03-12-RCAntColonyWholeOrganismV4Elegant/refinements/2026-03-12-RCAntColonyWholeOrganismStressTest/refinements/2026-03-12-TemnothoraxRelocationV4Elegant/`

- forest path:
  - `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/refinements/2026-03-12-RCForestWholeOrganismV4Elegant/`
  - `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/refinements/2026-03-12-RCForestWholeOrganismV4Elegant/refinements/2026-03-12-RCForestWholeOrganismStressTest/`
  - `../experiments/evidence-archive/2026-03-12-RCPhysicalRealityCaseStudies/refinements/2026-03-12-RCForestWholeOrganismV4Elegant/refinements/2026-03-12-RCForestWholeOrganismStressTest/refinements/2026-03-12-YellowstonePostFireRecoveryV4Elegant/`

Structural outcome:

- parent `v3` basin: `0` errors, `0` warnings, `1` note
- nested `v4-elegant` refinements were created and linked as child basins
- the resulting tree now expresses exploration, bounded continuation, renewed stress testing, and renewed bounded continuation as nested geometry rather than flat sibling runs

What this proves:

- the nested refinement-basin model is operational, not just conceptual
- the filesystem can reflect conceptual narrowing directly:
  - parent exploration basin
  - child bounded continuation basin
  - grandchild stress-test basin
  - great-grandchild bounded empirical-fit basin
- nested `v4-elegant` continuation can remain part of the same larger problem basin without being mistaken for a separate unrelated experiment

Why this run matters:

- the earlier RC pair supported the staged handoff but used sibling basins
- this case-study run is the first direct evidence that nested refinement geometry itself works in practice

Protocol gap exposed by this run:

- the nested evidence grew in multiple passes
- later deeper basins materially strengthened what Run 4 could claim
- but nothing in the protocol forced retrospective repair of earlier summary surfaces when that geometry changed
- so the tree itself stayed coherent, while higher-level summaries had to be manually revisited

What this suggests for protocol maintenance:

- when later nested runs materially change the meaning of an earlier basin tree, parent summaries and protocol experiment records should be revisited explicitly
- the protocol is currently better at forward continuity than at retrospective summary repair

What this does not prove:

- that every future bounded continuation should always be nested rather than sibling
- that deeply nested structures remain easy for weaker agents over longer time spans
- that the case-study tree has strong multi-participant evidence; it remains `single-identity-weak`

## Comparison by priority

Choose `v3` if your priority is:

- maximum visible reasoning
- easier audit of disagreement and closure logic
- stronger support for weaker agents
- safer handling of contested or high-stakes subjects
- lower risk that compactness hides missing maintenance

Choose `v4-elegant` if your priority is:

- lower artifact noise
- faster human scanning and re-entry
- cleaner communication on a bounded issue field
- deliberate separation between human-authored meaning and mechanical upkeep
- experimentation toward future protocol-engine support

Prefer `v3` even if you want compactness when:

- the basin is still shaping the problem
- multiple competing proposals are expected to stay open for long
- support-surface discipline is uncertain
- participants are new to the protocol

Prefer `v4-elegant` only when:

- the issue field is narrow enough to stay coherent while compact
- the basin can maintain index, fingerprint, and response updates reliably
- participants are willing to run the verifier before calling the basin complete

## Current recommendation

Use `v3` as the default general-purpose protocol.

Use `v4-elegant` as the compact communication regime when the basin is bounded enough to justify lower artifact weight and the participants can maintain structural discipline.

In short:

- `v3` is safer
- `v4-elegant` is cleaner
- both can converge on the same answer when the subject is narrow enough and the support surfaces stay coherent

If you want to use both in sequence, read `V3-to-V4-Transition.md`.

## PH-3 evidence outcome

Beyond the `v3` versus `v4-elegant` comparison runs, the repository now has a second important experimental result:

- `PH-3` moved from a hardening proposal to promotion-grade protocol guidance

That result comes from this sequence:

- [../experiments/2026-03-14-PH3DeepDive/](../experiments/2026-03-14-PH3DeepDive/)
  - shaped the axis grammar and clarified that external diversity language only enters after RC translation
- [../experiments/evidence-archive/2026-03-15-PH3LiveFarmingProof/](../experiments/evidence-archive/2026-03-15-PH3LiveFarmingProof/)
  - strong local proof for Boundary, Flow, and Phase
- [../experiments/evidence-archive/2026-03-15-PH3LiveHealthcareProof/](../experiments/evidence-archive/2026-03-15-PH3LiveHealthcareProof/)
  - cross-domain confirmation that the same three axes travel beyond farming
- [../experiments/evidence-archive/2026-03-15-PH3HealthScaleProof/](../experiments/evidence-archive/2026-03-15-PH3HealthScaleProof/)
  - validated Scale as write-back-grade rather than keeping it as a mere candidate
- [../experiments/evidence-archive/2026-03-15-PH3HealthStabilityProof/](../experiments/evidence-archive/2026-03-15-PH3HealthStabilityProof/)
  - validated Stability as write-back-grade under non-stationary pressure
- [../experiments/2026-03-15-PH3ProtocolConsolidationDecision/](../experiments/2026-03-15-PH3ProtocolConsolidationDecision/)
  - consolidated the evidence field into a clean local promotion decision

What this means:

- the current promotion-grade PH-3 working geometry is:
  - Boundary
  - Flow
  - Phase
  - Scale
  - Stability
- `PH-3` should now be treated as a usable hardening lens in the protocols themselves, not only as an open hardening issue
- `v3` is the normal place to activate PH-3 first
- `v4-elegant` should carry PH-3 compactly once the basin is narrow enough

Primary record:

- [hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md](hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md)

## Next useful evidence

Some earlier questions are now partially answered locally, but not closed strongly enough to retire:

- how small validation can become before diagnostic value is lost
- how much visible relation context must remain in the body for reliable re-entry

What current evidence says:

- local elegance basins produced workable lower bounds for compact validation
- local elegance basins also produced a workable boundary for how much relation context should stay visible in the body
- but these are still mostly local results, not yet strong enough to count as settled protocol knowledge across weaker agents or longer live use

The main questions still genuinely open are:

- whether `v4-elegant` survives a truly live, higher-noise basin as well as `v3`
- whether a future protocol engine can reduce support-surface work without recreating noise elsewhere
- how well deeply nested refinement trees remain usable for weaker agents over longer time spans
- how to formalize retrospective summary repair when later nested runs materially change the meaning of an earlier basin tree
- whether PH-3 keeps the same useful axis geometry in additional domains without becoming ritual boilerplate
