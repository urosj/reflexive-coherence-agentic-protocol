# Iteration 2: Artifact Returnability Standard

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Accepted
**Depends on:** `bootstrap-a2.md`, `iteration-1.md`

## Purpose

This iteration applies the `iteration-1.md` loop to a specific protocol weakness: artifacts can be coherent and still fail full returnability if their derivation is not standardized.

The result of this iteration is a reusable artifact template that future protocol artifacts can adopt by default.

## Validation outcome

This iteration is treated as accepted protocol structure because it now has a positive validation link:

- `validation-iteration-2-urulama.md`

The review also clarified an important correction to carry forward: protocol identities are broader than roles. Reusable and returnable concepts, processes, artifact forms, and transition patterns may also function as identities.

## INTENT

- tension: current artifacts explain more than before, but the path from source principles to final structure is still too easy to lose unless every artifact carries the same derivation shape.
- target artifact: `artifact-template.md`
- success condition: another participant can open a future artifact written from the template and reconstruct its source artifacts, decision rule, alternatives, and validation state without needing conversation history.

## BOUNDARY

- invariants:
  - local coherence invariant
  - returnability invariant
  - bounded exploration invariant
  - trace invariant
  - acceptance invariant
- hard no:
  - do not change the four-identity loop from `iteration-1.md`
  - do not introduce a global memory system in this iteration
  - do not rely on `bootstrap.md`
- allowed probes:
  - compare candidate ways of carrying derivation across artifacts
  - reduce the chosen structure to the smallest reusable template

## PROBE

### Probe 1

- actor: No Fixed Point
- action: inspect `bootstrap-a2.md` and `iteration-1.md` for what is still missing when trying to reconstruct decisions locally.
- result: derivation is present, but only because those specific artifacts were manually amended. The protocol still lacks a default artifact shape that forces future contributors to preserve lineage.
- remaining uncertainty: whether the right solution is a template, a ledger, or stricter per-iteration rules.

### Probe 2

- actor: No Fixed Point
- action: compare three candidate responses to the returnability gap.
- result:
  - candidate A: rely on each iteration author to remember derivation sections manually
    - rejected because returnability would depend on discipline rather than structure
  - candidate B: create a separate global ledger of derivations
    - rejected because local artifacts would still be incomplete on their own
  - candidate C: create one reusable artifact template that embeds intent, boundary, derivation, trace, and validation state
    - preferred because it preserves local coherence and scales across artifact types
- remaining uncertainty: how minimal the template can be without dropping required context.

## DELTA

- proposed change: add `artifact-template.md` as the default structure for future protocol artifacts in this experiment.
- why this over alternatives: it is the smallest change that makes derivation and validation state structurally expected instead of optionally remembered.
- expected effect on returnability: future artifacts should be self-explaining enough that another participant can reconstruct both content and lineage from the file itself.

## Derivation from Iteration 1

This iteration was shaped using the identities and transition logic defined in `iteration-1.md`.

### Operational identity mapping

| Iteration 1 identity | How it was used here |
| --- | --- |
| `Framer` | Named the tension as incomplete artifact-level returnability and bounded the target to one artifact template. |
| `Explorer` | Compared candidate solutions for preserving derivation: manual discipline, global ledger, reusable template. |
| `Synthesizer` | Collapsed the probe results into one delta: standardize a reusable artifact template. |
| `Witness` | Positively validated by `validation-iteration-2-urulama.md`, confirming that the template is a coherent step and adding the correction that identities are broader than roles. |

### Alternatives considered

1. Keep derivation requirements only in `bootstrap-a2.md`.
   Rejected because it leaves compliance implicit and easy to forget.
2. Add derivation sections only to iteration files.
   Rejected because other artifact types would remain underspecified.
3. Create a global lineage ledger first.
   Rejected because artifacts would still fail local returnability.

### Reduction rule used

The design rule for this iteration was:

> add the smallest reusable artifact that makes derivation, trace, and validation state locally visible by default

## Proposed artifact set

This iteration proposes one new reusable artifact:

1. `artifact-template.md`

That template is meant to be copied and specialized for future:

- bootstraps
- iterations
- identity definitions
- transition definitions
- protocol decisions

## Acceptance rule

This iteration succeeds if a second participant can review `artifact-template.md` and confirm:

1. it preserves the returnability requirements of `bootstrap-a2.md`
2. it is compatible with the execution loop in `iteration-1.md`
3. it is general enough for multiple artifact types
4. it does not add more structure than necessary

## Failure handling

- If the template is too heavy for routine use, reopen and reduce sections.
- If the template fails to expose derivation clearly, reopen and strengthen the derivation block.
- If future artifacts still require conversation history to be understood, this iteration has not achieved its purpose.

## Relation trace

| Responder | Response artifact | Aspect | Relation | Notes |
| --- | --- | --- | --- | --- |
| urulama | `validation-iteration-2-urulama.md` | validation | validates | Positive validation of the artifact-level returnability standard. |

## Validation state

- positive validation links: `validation-iteration-2-urulama.md`
- contradictory validation links:
- current acceptance state: accepted

## Activity trace

- actor: No Fixed Point
- date: 2026-03-10
- purpose: Use the Iteration 1 loop to standardize artifact-level returnability.
- probe or change: Compared alternative ways to preserve derivation and selected a reusable artifact template.
- source artifact(s): `bootstrap-a2.md`, `iteration-1.md`
- source concept(s) or principle(s): returnability, trace, derivation requirement, probe before commitment, progress requires positive validation.
- decision rule: choose the smallest reusable structure that makes lineage locally reconstructable.
- alternatives considered: manual derivation discipline; iteration-only derivation sections; global ledger first.
- boundary / invariant considered: local coherence, returnability, bounded exploration, trace, second-participant validation.
- result: `iteration-2.md` and `artifact-template.md` proposed.
- remaining uncertainty: whether the template is minimal enough for routine use.
- requested validation from: another agent or human operator
