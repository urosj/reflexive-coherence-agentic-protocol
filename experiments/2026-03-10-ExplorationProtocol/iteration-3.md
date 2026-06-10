# Iteration 3: Open Artifact Ecology

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Accepted
**Depends on:** `bootstrap-a2.md`, `iteration-1.md`, `iteration-2.md`

## Purpose

This iteration extends the protocol from one generic artifact template toward an open artifact ecology.

The goal is not to freeze the world of artifacts. The goal is to define a small set of core artifact species that can shape the field differently while keeping the ecology open to further emergence.

## Validation outcome

This iteration is treated as accepted protocol structure because it now has a positive validation link:

- `validation-iteration-3-urulama.md`

## INTENT

- tension: one generic artifact template preserves returnability, but it also risks bounding the artifact world too tightly and conflating proposal, implementation, and validation into one shape.
- target artifact: `artifact-ecology.md`
- success condition: another participant can see how proposal, implementation, and validation act as distinct artifact species, use their dedicated templates, and still understand that new artifact species may emerge later.

## BOUNDARY

- invariants:
  - local coherence invariant
  - returnability invariant
  - bounded exploration invariant
  - geometry invariant
  - validation invariant
  - acceptance invariant
- hard no:
  - do not collapse proposal, implementation, and validation back into one mandatory artifact shape
  - do not define a closed ontology of all future artifact kinds
  - do not rely on `bootstrap.md`
- allowed probes:
  - compare single-template, closed-family, and open-family approaches
  - define only the smallest viable core species for now

## PROBE

### Probe 1

- actor: No Fixed Point
- action: inspect the current single generic template against the newer model of proposals, implementations, and validations as different communicative traces.
- result: the generic template can carry all three, but only by flattening their differences. That preserves traceability but weakens the field-specific character of each artifact type.
- remaining uncertainty: whether to replace the generic template entirely or keep it as fallback.

### Probe 2

- actor: No Fixed Point
- action: compare three candidate structures for the artifact world.
- result:
  - candidate A: keep one universal template only
    - rejected because it implicitly bounds the artifact world around one shape
  - candidate B: create a fixed closed family of all allowed artifact types
    - rejected because the protocol should allow new artifact species to emerge from the work itself
  - candidate C: create an open artifact ecology with three core templates and one generic fallback
    - preferred because it preserves distinction without freezing the future
- remaining uncertainty: how explicitly the emergence rule for new artifact species should be stated.

## DELTA

- proposed change: add `artifact-ecology.md`, `proposal-template.md`, `implementation-template.md`, and `validation-template.md`; revise `artifact-template.md` into a generic fallback for mixed or emergent species.
- why this over alternatives: it gives the field distinct pheromone-like traces for proposal, implementation, and validation while preserving openness for future species.
- expected effect on returnability: participants should be able to identify not only what an artifact says, but what kind of field-action it performs.
- implementation artifact, if any: `artifact-ecology.md`, `proposal-template.md`, `implementation-template.md`, `validation-template.md`

## Derivation from prior iterations

This iteration continues the accepted operational loop from `iteration-1.md` and extends the returnability work from `iteration-2.md`.

### Decision mapping

| Iteration choice | Source basis | Why this choice was made |
| --- | --- | --- |
| Open artifact ecology | `bootstrap-a2.md` concepts: geometry, proposal, implementation, validation | The problem space is carried by artifacts and links, so artifact kinds should not be artificially collapsed. |
| Three core species | `bootstrap-a2.md` communication model | Proposal, implementation, and validation shape the field differently and should remain distinguishable. |
| Generic fallback retained | `iteration-2.md` returnability concerns | Some artifacts will be mixed or emergent before they deserve their own dedicated species. |
| No closed ontology | LoB-style open communication and spark emergence | The protocol should permit new artifact species to appear when recurring patterns stabilize into coherent basins. |

### Alternatives considered

1. Replace the generic template entirely.
   Rejected because mixed or novel artifacts still need a returnable fallback shape.
2. Add only proposal and implementation templates.
   Rejected because validation is also a distinct communicative trait and must remain visible.
3. Define many artifact species immediately.
   Rejected because the ecology should remain open and only define stable cores when needed.

### Reduction rule used

The design rule for this iteration was:

> define only the minimum stable artifact species needed to distinguish field actions, and leave the rest of the ecology open

## Proposed artifact set

This iteration proposes the following artifacts:

1. `artifact-ecology.md`
2. `proposal-template.md`
3. `implementation-template.md`
4. `validation-template.md`
5. revised `artifact-template.md` as generic fallback

## Acceptance rule

This iteration succeeds if a second participant can confirm:

1. the artifact world is no longer implicitly bounded to one template
2. proposal, implementation, and validation are distinguishable in practice
3. the generic template still supports mixed or emergent artifacts
4. the ecology remains open to new artifact species

## Failure handling

- If the specialized templates drift back into one interchangeable shape, reopen and sharpen their differences.
- If the ecology starts to behave like a closed taxonomy, reopen and weaken the species boundary.
- If mixed artifacts become impossible to record, strengthen the fallback role of `artifact-template.md`.

## Relation trace

| Responder | Response artifact | Aspect | Relation | Notes |
| --- | --- | --- | --- | --- |
| urulama | `validation-iteration-3-urulama.md` | validation | validates | Positive validation of the move from one template to an open artifact ecology. |

## Validation state

- positive validation links: `validation-iteration-3-urulama.md`
- contradictory validation links:
- current acceptance state: accepted

## Activity trace

- actor: No Fixed Point
- date: 2026-03-10
- purpose: Extend the protocol from one generic artifact template to an open artifact ecology.
- artifact aspect: proposal | implementation | validation | mixed
- proposal, probe, or change: Compared artifact-world models and selected an open ecology with three core species plus a generic fallback.
- source artifact(s): `bootstrap-a2.md`, `iteration-1.md`, `iteration-2.md`, `artifact-template.md`
- source concept(s) or principle(s): geometry, proposal, implementation, validation, openness of identity, returnability.
- decision rule: distinguish stable artifact species without closing the future ecology.
- alternatives considered: single universal template; fixed closed family; open family with fallback.
- boundary / invariant considered: local coherence, returnability, geometry, validation, acceptance.
- geometry links touched: `artifact-ecology.md` to specialized templates and generic fallback.
- result: Iteration 3 proposes an open artifact family and supporting templates.
- validation focus: whether specialized templates improve navigability without bounding future artifact kinds.
- peer response:
- consensus notes:
- remaining uncertainty: what future artifact species should emerge next, if any.
- requested validation from: another agent or human operator
