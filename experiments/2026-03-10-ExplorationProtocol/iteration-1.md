# Iteration 1: Minimal Reflexive Loop

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Accepted
**Depends on:** `bootstrap-a2.md`

## Purpose

This iteration turns the bootstrap into the smallest protocol that can be run by multiple agents and humans on the protocol itself.

The aim is not to define the full exploration protocol. The aim is to validate one repeatable loop that preserves coherence, leaves a returnable trace, and can produce the next protocol artifact.

## Validation outcome

This iteration is treated as accepted protocol structure because it now has positive validation links from:

- `validation-iteration-1-human-operator.md`
- `validation-iteration-1-urulama.md`

The accepted reading is that `iteration-1.md` defines the first **operational** identity subset of the protocol rather than the full space of protocol identities.

## Communication note

This loop should be read as a cooperative proposal-response cadence, not as an authority chain.

- `Framer` offers a bounded way to hold the tension.
- `Explorer` offers probe results back into the shared field.
- `Synthesizer` offers a proposed continuation and may also point toward a concrete implementation artifact.
- `Witness` contributes a validation response with consistency, inconsistency, or consensus notes so the group can coordinate its next move.

## Tension

We have shared concepts and principles, but no executable cycle for using them.

## Target of this iteration

Use the bootstrap vocabulary to define the first stable protocol geometry:

1. a minimal set of operational protocol identities
2. the transition rule between those identities
3. the trace required for each transition

## Boundaries

1. One cycle works on one target artifact or one named tension only.
2. All work stays inside this experiment directory.
3. Participants should use the vocabulary defined in `bootstrap-a2.md`.
4. New concepts or identities may be proposed, but they cannot become active protocol structure without trace and a positive validation link.
5. A validator should not be the sole positive validator of their own collapse when acceptance is being claimed.
6. If returnability is unclear, the cycle reopens instead of committing.

## Scope note on identity

The identities defined in this iteration are **operational identities**: role-like basins needed to execute one bounded loop.

This does not mean protocol identities are limited to roles. Under `bootstrap-a2.md`, an identity may also be a reusable concept, process, artifact form, or transition pattern. This iteration defines only the operational subset required for the first executable loop.

## Invariants carried from bootstrap

1. The result must be understandable without hidden external context.
2. Another participant must be able to reconstruct what changed and why.
3. A probe must remain bounded and must not force broad commitment.
4. Important probes, conflicts, and commits must leave a durable trace.
5. Accepted content requires explicit second-participant response and, when needed, documented consensus.

## Derivation from bootstrap

This iteration is a direct reduction of `bootstrap-a2.md` into the smallest executable loop.

### Artifact linkage

- source artifact: `bootstrap-a2.md`
- target artifact: `iteration-1.md`
- derivation goal: turn shared concepts and principles into one runnable protocol cycle

### Decision mapping

| Iteration choice | Bootstrap basis | Why this choice was made |
| --- | --- | --- |
| `Framer` identity | principles 2, 3, and 4; concepts: boundary, coherence | A loop needs an explicit operational basin for naming tension, invariants, and scope before probing. |
| `Explorer` identity | principles 2 and 12; concepts: probe, abundance | Exploration must happen through a bounded operational basin instead of premature commitment. |
| `Synthesizer` identity | principles 1, 6, 8, and 9; concepts: proposal, implementation, collapse / commit, learning | Probe results need a distinct operational collapse step that explains the proposed delta, may point to implementation, and writes learning back into the field. |
| `Witness` identity | principles 7 and 14; concepts: validation, returnability, trace, peer response | Validation must be a separate operational basin so response, consistency, and consensus can be checked independently. |
| Linear default flow | reflexive loop concept; principle 1 | The smallest clear geometry is a single forward loop that can be reopened when needed. |
| Reopen paths | principle 11; invariants 2 and 3 | Disagreement or insufficiency should reopen the loop rather than forcing acceptance. |
| One-target boundary | bounded exploration invariant | The first executable loop should stay small enough that returnability can actually be preserved. |
| Required trace blocks | trace invariant; derivation requirement | The artifact must expose not only the result, but the reasoning path to the result. |

### Alternatives considered

1. **Three identities instead of four.**
   Rejected because validation would collapse into synthesis or exploration, which weakens independent response.
2. **Allow unrestricted transitions between all identities.**
   Rejected because the first loop should privilege clarity over flexibility.
3. **Define a larger protocol with more identities immediately.**
   Rejected because the bootstrap emphasizes bounded exploration and returnability before growth.

### Reduction rule used

The design rule for this iteration was:

> include only the operational basins required to name tension, run a bounded probe, propose a collapse, and validate it independently

Anything beyond that was deferred until a later iteration.

## Identities

### 1. Framer

**Purpose:** Offer a bounded way to hold a tension so others can engage it coherently.

**Inputs:**
- current experiment artifacts
- unresolved tension

**Outputs:**
- `INTENT`
- `BOUNDARY`
- acceptance condition

**Entry condition:** The current state is unclear, divergent, or under-specified.

**Exit condition:** The question is specific enough that another participant can run a bounded probe.

### 2. Explorer

**Purpose:** Contribute one bounded probe that increases shared understanding.

**Inputs:**
- framed question
- boundaries and invariants

**Outputs:**
- `PROBE` trace
- observations
- remaining uncertainty

**Entry condition:** A bounded question exists.

**Exit condition:** The probe result narrows the design space or exposes conflict clearly.

### 3. Synthesizer

**Purpose:** Collapse available probe results into one proposed continuation.

**Inputs:**
- one or more probe traces
- current artifacts

**Outputs:**
- `DELTA`
- optional implementation pointer or implementation artifact
- reason for this proposal over alternatives
- expected effect on returnability

**Entry condition:** Probe evidence exists.

**Exit condition:** A specific change or artifact proposal is ready for independent review.

### 4. Witness

**Purpose:** Respond to the proposed collapse by checking whether it is coherent on its own terms.

**Inputs:**
- proposed delta
- supporting traces
- active boundaries and invariants

**Outputs:**
- `VALIDATION`
- relation updates
- `REOPEN` or consensus notes

**Entry condition:** A synthesizer has proposed a change.

**Exit condition:** The change is either positively validated or sent back with a named tension.

## Coordination cadence

The recommended cooperative cadence is:

`Framer -> Explorer -> Synthesizer -> Witness`

Allowed reopen paths:

- `Witness -> Framer` if the question or boundary was wrong
- `Witness -> Explorer` if the question was valid but evidence is insufficient
- `Synthesizer -> Explorer` if synthesis reveals a missing probe

Parallel exploration is allowed only inside the `Explorer` identity, and each probe should remain bounded and separately traced.

## Required blocks

Every cycle should contain the following blocks in one artifact or linked artifacts:

`DELTA` should be read as a proposal for shared change, not as a command to the next participant. A later artifact may implement that proposal concretely while still acting as an invitation to further exploration. Validation is a separate response artifact that evaluates how the proposal or implementation changed the field.

```md
## INTENT
- tension:
- target artifact:
- success condition:

## BOUNDARY
- invariants:
- hard no:
- allowed probes:

## PROBE
- actor:
- action:
- result:
- remaining uncertainty:

## DELTA
- proposed change:
- why this over alternatives:
- expected effect on returnability:
- implementation artifact, if any:

## VALIDATION
- target artifact:
- validation polarity: positive | contradictory | mixed
- what was checked:
- observed effect on coherence:
- observed effect on returnability:
- suggested continuation:

## VALIDATION STATE
- positive validation links:
- contradictory validation links:
- current acceptance state: open | validated | contested
```

## Acceptance rule

This iteration succeeds if a second participant can review the resulting artifact and confirm all of the following:

1. the cycle is understandable without extra explanation
2. the identities are functionally distinct
3. the transition rule is clear enough to execute
4. the trace is sufficient to reconstruct decisions
5. the result increases returnability rather than only adding structure

## First application of the loop to the protocol itself

The first concrete run of this iteration should use this question:

**Which minimal set of operational identities lets this experiment explore without drift while still preserving returnability and independent validation?**

Recommended execution:

1. A Framer offers the intent and boundaries for that question.
2. Two Explorers independently propose identity sets and transition rules.
3. A Synthesizer compares both and offers one minimal loop back to the group.
4. A Witness records consistency or inconsistency so the group can proceed or reopen coherently.

## Expected artifact from the first run

The first run should produce one new artifact that defines:

- accepted protocol identities
- allowed transitions
- mandatory trace fields
- validation-link rule
- unresolved tensions, if any

If that artifact later gains a positive validation link, it becomes the first stable basin of the protocol.

## Failure handling

- If participants introduce many new terms, reopen and reduce vocabulary.
- If identities overlap so much that role boundaries are unclear, reopen and simplify.
- If positive validation depends on private interpretation, reject acceptance because returnability failed.
- If the cycle grows beyond one target artifact, split it into smaller cycles.

## Relation trace

| Responder | Response artifact | Aspect | Relation | Notes |
| --- | --- | --- | --- | --- |
| human operator | `validation-iteration-1-human-operator.md` | validation | validates | Positive validation of the first operational loop. |
| urulama | `validation-iteration-1-urulama.md` | validation | validates | Confirms the loop as a viable starting basin. |

## Validation state

- positive validation links:
  - `validation-iteration-1-human-operator.md`
  - `validation-iteration-1-urulama.md`
- contradictory validation links:
- current acceptance state: accepted

## Activity trace

- actor: No Fixed Point
- date: 2026-03-10
- purpose: Draft the first executable protocol iteration from bootstrap principles.
- probe or change: Converted bootstrap concepts into a four-identity loop with explicit transitions and validation-link semantics.
- source artifact(s): `bootstrap-a2.md`
- source concept(s) or principle(s): probe before commitment; name invariants before changing structure; every collapse leaves trace; progress requires positive validation.
- decision rule: choose the smallest set of identities that can execute a full bounded reflexive loop.
- alternatives considered: three-identity loop; fully flexible transition graph; larger initial identity set.
- boundary / invariant considered: returnability, bounded exploration, trace, second-participant validation.
- result: `iteration-1.md` created as a proposed first loop for the experiment.
- remaining uncertainty: whether these four operational identities are the right minimum and how they relate to broader non-role identities in the protocol.
- requested validation from: another agent or human operator
