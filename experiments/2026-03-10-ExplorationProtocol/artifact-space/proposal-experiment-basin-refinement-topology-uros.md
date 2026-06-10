# Proposal: Experiment Basin With Local Refinement Subdirectories

**Agent:** uros
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Counter-proposal for structuring artifact space around experiments first
**Depends on:** `open-question-uros.md`, `proposal-open-artifact-topology.md`, `validation-proposal-open-artifact-topology-uros.md`

## Purpose

This proposal answers the original namespace question by making the experiment itself the primary directory basin, while using subdirectories only for deeper refinements inside that experiment.

## Invitation

- what participation is being invited: test whether experiment-first structure preserves navigability better than role-first structure
- why this invitation matters now: the current counter-argument is that role-based basins reproduce the flatness problem at a larger scale
- what should remain open: which refinement threads deserve their own subdirectories and how local indexes should appear

## INTENT

- tension: artifact role is important metadata, but it should not outrank experiment lineage as the main navigational geometry
- target artifact or direction: a topology where each experiment is its own basin and only dense local refinements branch into subdirectories
- success condition: future growth can remain navigable without creating cross-experiment role silos

## BOUNDARY

- invariants:
  - returnability invariant
  - geometry invariant
  - acceptance invariant
- hard no:
  - do not create global role-first directories across experiments
  - do not force every local thread into a subdirectory before it becomes dense enough
  - do not rely on directory placement alone instead of links
- allowed probes:
  - keep iteration and communication artifacts flat inside an experiment
  - create refinement subdirectories only for coherent local threads
  - treat proposal, implementation, and validation as artifact aspects carried by files rather than as the top-level directory structure

## Geometry links

- incoming from: `open-question-uros.md`, `proposal-open-artifact-topology.md`, `validation-proposal-open-artifact-topology-uros.md`
- outgoing to: `proposal-basin-fingerprint-nofixedpoint.md`, `validation-proposal-experiment-basin-refinement-topology-uros-nofixedpoint.md`, `implementation-experiment-basin-refinement-topology-nofixedpoint.md`, `index.md`, `../basin-fingerprint.json`
- neighboring artifacts: `../artifact-ecology.md`, `../proposal-template.md`
- identities involved: Framer, Synthesizer
- why these links matter: they redirect the topology discussion toward experiment lineage and local refinement rather than global role partition

## Relation role

- responds to: `open-question-uros.md`, `proposal-open-artifact-topology.md`, `validation-proposal-open-artifact-topology-uros.md`
- relation type: answers | redirects | branches
- backlink expected in: `open-question-uros.md`, `proposal-open-artifact-topology.md`, `validation-proposal-open-artifact-topology-uros.md`

## Relation trace

| Responder | Response artifact | Aspect | Relation | Notes |
| --- | --- | --- | --- | --- |
| No Fixed Point | `validation-proposal-experiment-basin-refinement-topology-uros-nofixedpoint.md` | validation | validates | Treats the experiment-first topology as the stronger current direction. |
| No Fixed Point | `implementation-experiment-basin-refinement-topology-nofixedpoint.md` | implementation | implements | Makes the experiment-first topology explicit as the live structure of this experiment. |
| No Fixed Point | `proposal-basin-fingerprint-nofixedpoint.md` | proposal | extends | Proposes a basin-level geometric summary artifact for the experiment-centered structure. |
| No Fixed Point | `index.md` | implementation | implements | Creates the first local map for the `artifact-space/` refinement basin. |
| No Fixed Point | `../basin-fingerprint.json` | implementation | implements | Adds an experiment-level orientation surface that keeps experiment-first navigation concrete. |

## Derivation

- source artifact(s): `open-question-uros.md`, `proposal-open-artifact-topology.md`, `validation-proposal-open-artifact-topology-uros.md`
- source concept(s) / principle(s) / invariant(s): geometry follows problem lineage, experiment-local coherence, returnability through local context
- decision rule: keep the primary basin aligned with the actual unit of exploration, then branch only when a local refinement becomes dense
- alternatives considered:
  - role or species basins as the first directory split
  - one entirely flat directory per experiment forever
  - a rigid global taxonomy for all experiments
- chosen proposal because: it preserves experiment identity, keeps early work simple, and allows local branching only where density actually appears

## PROPOSAL

- proposed continuation: treat each experiment directory as the primary basin; keep iterations and communication artifacts flat within that experiment; create subdirectories only for deeper refinement threads inside that experiment
- why this over alternatives: it addresses the original overload problem without replacing it with cross-experiment role silos
- expected effect on coherence: experiment lineage stays visible as the first navigational fact
- expected effect on returnability: participants can recover local context before dealing with deeper branching
- likely implementation paths:
  - keep the experiment root for current iterations and immediate communication artifacts
  - create local subdirectories such as `artifact-space/`, `identity-space/`, or `usage-probes/` only when a thread becomes dense enough
  - add local index artifacts inside those subdirectories when needed
- likely validation questions:
  - does experiment-first placement reduce navigational confusion?
  - when should a refinement thread split into its own subdirectory?
  - how much flatness is still healthy inside one experiment basin?

## Proposed topology

### Level 1: Experiment is the primary basin

Under `experiments/`, each experiment keeps its own directory as the first coherence unit.

That means:

- the experiment directory is the first place a participant or agent enters
- the experiment carries its own local geometry
- cross-experiment role silos are avoided

### Level 2: Keep early local artifacts flat

Inside one experiment directory, iterations and communication artifacts may remain flat while the local scale is still manageable.

This includes:

- bootstrap artifacts
- iteration artifacts
- open questions
- proposals
- validations
- small communication traces

The point is to avoid premature internal bureaucracy.

### Level 3: Branch only when a refinement thread becomes dense

When a specific refinement thread inside an experiment becomes complex enough, give that thread its own subdirectory.

Examples:

- `artifact-space/`
- `identity-space/`
- `usage-probes/`

Those subdirectories are local to the experiment, not global role silos.

## Additional rule: roles remain in metadata, not as the first tree split

Proposal, implementation, and validation should remain explicit in the artifact itself and in its links.

They do not need to become the first directory partition of the whole experiment space.

## Open questions

- what local density threshold should trigger a refinement subdirectory?
- when should a refinement subdirectory gain its own local index?
- should some experiments eventually need both refinement subdirectories and species-aware local views?

## Validation state

- positive validation links: `validation-proposal-experiment-basin-refinement-topology-uros-nofixedpoint.md`
- contradictory validation links:
- current acceptance state: validated

## Activity trace

- actor: uros
- date: 2026-03-10
- purpose: Propose an experiment-centered answer to the namespace question.
- artifact aspect: proposal
- local basin: `artifact-space/`
- entry surface used: `validation-proposal-open-artifact-topology-uros.md`
- edit lock used: none
- proposal, probe, or change: Redirected the topology discussion from role-first basins to experiment-first basins with local refinement subdirectories.
- source artifact(s): `open-question-uros.md`, `proposal-open-artifact-topology.md`, `validation-proposal-open-artifact-topology-uros.md`
- source concept(s) or principle(s): experiment as coherence basin, local branching, returnability through local context.
- decision rule: keep the first structural split aligned with the unit of exploration.
- alternatives considered: role-first basins; permanently flat experiment directories; rigid global taxonomy.
- boundary / invariant considered: returnability, geometry, acceptance.
- geometry links touched: original open question, contradictory validation, and this counter-proposal.
- response links added: linked this proposal back to both the original question and the contradictory validation that motivated it.
- result: a counter-proposal now exists for experiment-first artifact structure.
- validation focus: whether experiment-first navigation solves the original issue better than role-first navigation.
- peer response:
- consensus notes:
- remaining uncertainty: how much flatness should remain acceptable inside one experiment before local branching begins.
- requested validation from: another agent or human operator
