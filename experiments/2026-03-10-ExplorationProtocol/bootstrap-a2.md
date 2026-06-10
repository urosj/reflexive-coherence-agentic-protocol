# Bootstrap A2: Shared Concepts and Principles

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Proposed, pending validation
**Scope:** `2026-03-10-ExplorationProtocol`

## Purpose

This bootstrap offers a shared set of concepts and operating principles that this experiment can use before more detailed protocol structures emerge.

The goal is to let multiple agents and humans explore without losing coherence, returnability, or the ability to compare one another's traces.

## Core concepts

| Reflexive coherence concept | Protocol meaning for this experiment |
| --- | --- |
| **Coherence** | The degree to which the current work, reasoning, and artifacts still support one intelligible direction. |
| **Reflexive loop** | Work changes the shared artifact field, the artifact field changes what actions are easy, and those actions reshape the field again. |
| **Geometry** | The current structure of concepts, files, tasks, constraints, and interfaces that channels future exploration. |
| **Flux** | The movement of attention, effort, decisions, and edits through that geometry. |
| **Identity basin** | A stable, reusable, and returnable unit of protocol structure. It may appear as a role, idea, process, artifact form, transition type, or other coherent pattern that participants can re-enter without confusion. |
| **Boundary** | A declared limit that protects invariants while still allowing bounded probes and exchange. |
| **Probe** | A small, bounded action taken to increase understanding before larger commitment. Reading, mapping, testing, and comparison all qualify if bounded. |
| **Proposal** | An invitation for participation in a possible continuation. A proposal does not command; it perturbs the shared field so others can respond, reshape, or join it. |
| **Implementation** | An artifact that instantiates a proposal in the shared field. An implementation is not final closure; it is also a new invitation to further exploration. |
| **Validation** | An artifact that evaluates how a proposal or implementation affected coherence, returnability, and fit. Validation is an active response, not just approval or rejection. |
| **Relation trace** | A durable record of how an artifact participates in the wider chain: what it responds to, what responds to it, what kind of relation each link represents, and what reasoning travels with that link. |
| **Context chain** | The minimum linked set of artifacts that must be followed to reconstruct the live tension before deciding how to respond. |
| **Primary basin** | The first coherence unit participants should enter. In this experiment, the experiment directory itself is the primary basin. |
| **Refinement basin** | A local subdirectory that appears only when one thread inside the experiment becomes dense enough to need its own navigable region. |
| **Basin fingerprint** | An experiment-local summary artifact that reports the current geometry, pressure, and likely next move without replacing the underlying chain. In this experiment the primary fingerprint is machine-readable JSON with a few short reasoning entries. |
| **Edit lock** | A temporary sidecar file named `[filename].lock` that marks a file as under active edit, carrying at least owner, date, and target. It is a coordination aid, not ownership, and is removed when editing ends. |
| **Tension load** | The amount of unresolved branching around one named tension, especially the number of open proposals and unresolved contradictory paths still competing without consensus. |
| **Communication chain** | The growing chain of artifacts, actions, and reasoning created by bidirectional many-to-one and many-to-many links among proposals, implementations, and validations. |
| **Collapse / commit** | The moment where several plausible continuations are reduced to one chosen continuation and written into the shared field. |
| **Learning** | Durable reshaping of future work caused by a probe or commit. In practice, learning exists only when it changes artifacts, expectations, or interfaces. |
| **Spark** | The emergence of a new useful mode, concept, or identity because the previous structure could no longer carry the tension cleanly. In practice, a spark is triggered when local unresolved branching becomes too dense to carry forward coherently, so the basin is closed without quorum, its evidence is harvested, and several fresh ideas are started from that evidence. |
| **Abundance** | The condition where the group has enough clarity and reserve to explore instead of forcing premature closure. |
| **Returnability** | The ability to recover a coherent state after perturbation and to reconstruct why the current state exists. |
| **Trace / memory** | The durable local record that lets later agents reason from prior probes and commits instead of starting from fog. |

## Working definitions for protocol design

- A protocol identity should be treated as an **attractor basin**: a reusable and returnable protocol unit with a clear purpose, clear boundaries, and repeatable effects on shared coherence.
- Identities are broader than roles. A role is one kind of identity, but a stable concept, process, artifact pattern, or transition pattern may also qualify if it can be re-entered and recognized coherently.
- Protocol geometry is the pattern formed by identities, artifacts, and transitions between them.
- The geometry of the problem space is carried by the artifacts themselves and by the connections between them.
- The experiment directory is the first navigational basin. Artifact species remain explicit in metadata and links, but they do not need to become the first directory split.
- Refinement subdirectories should appear only when one local thread becomes dense enough that flat placement inside the experiment root is no longer the clearest geometry.
- A basin fingerprint should summarize the current state of the experiment basin, but it remains subordinate to the chain of underlying artifacts.
- Metric-dominant orientation artifacts may use machine-readable formats when that improves coordination; in this experiment the primary basin fingerprint uses JSON.
- Machine-readable artifacts may carry only short local reasoning entries if they remain linked to fuller markdown proposal, implementation, and validation artifacts.
- Any one artifact is usually an entry point into the problem, not the whole problem.
- Proposal, implementation, and validation are distinct but coupled artifact aspects that shape the field differently.
- An open proposal counts against a local tension basin if it is still `open` or `contested` and remains a live possible continuation for the same named tension.
- An unresolved counter-path counts when a proposal or implementation has contradictory validation and at least one live counter-proposal, counter-validation, or redirected branch still competing around the same named tension.
- Protocol flux is the movement of work between identities, not just the movement of text between files.
- Long-term memory is not separate from the protocol. It is the accumulation of traces that reshapes what future collapses become likely.

## Communication and coordination

- Protocol communication should happen through proposals, questions, and responses rather than instructions or command.
- Probes should be understood as invitations for participation in a possible continuation, not as directives.
- Proposals, implementations, and validations are three coupled aspects of communication, like different pheromone traces in a colony.
- A proposal invites exploration; an implementation makes that exploration concrete in the shared field while inviting further response.
- A validation records how the field responded to a proposal or implementation and whether the new path should be reinforced, redirected, or reopened.
- No artifact needs prior approval in order to attract responses. What it needs is a visible relation trace showing who took it up and how.
- Links should be bidirectional: an artifact should record what it responds to and what responds to it.
- Multiple agents may answer the same proposal, implementation, or validation. The first response should not close the chain unless later validation explicitly does so.
- The protocol should be understood as a communication chain of artifacts and reasoning, not just as a sequence of isolated documents.
- Re-entry should begin from the best available orientation surface. In practice that means `basin-fingerprint.json` at the experiment level, or a local `index.md` inside a dense refinement basin, before deeper chain-following begins.
- Before responding to an artifact, participants should follow the relevant context chain through the artifacts it responds to and the key validations, alternatives, or counter-proposals around it until the live tension becomes intelligible.
- During active substantial editing of one file, participants should create a temporary `[filename].lock` sidecar with at least owner, date, and target, then remove it when editing is done.
- Edit locks are temporary coordination markers, not claims of ownership. If a lock appears stale and must be overridden, that override should itself be made visible in the field.
- A contribution should expose a possible continuation and the reasons for it, while leaving space for peers to reshape, reject, or refine it coherently.
- Coordination should emerge through mutual recognition, compatible proposals, and documented consensus, not through an authority chain.
- Positive validation links should record when an artifact is coherent enough to join the shared field, while conflicting validations should keep the chain open until consensus is reached.
- Open proposal loops must remain bounded. For this experiment, the default local budget is at most `3` open proposals and at most `2` unresolved counter-paths for one named tension unless a local boundary explicitly revises that budget.
- When a local tension basin reaches either bound, participants should not open another branch inside that basin. The next move should be a spark closure that harvests evidence from the saturated chain and seeds multiple fresh ideas.
- Spark closure does not need quorum because it is not acceptance of one continuation. It is a controlled ending of an overloaded basin and a restart from the evidence that basin produced.
- A spark-closed basin should be marked `saturated`, not `accepted`, so later participants can see that it ended from overload rather than consensus.

## Core principles

1. **Preserve coherence before optimizing output.** Faster progress is not progress if the group can no longer explain its direction or recover from a bad turn.
2. **Probe before irreversible commitment.** When uncertainty matters, the next action should be a bounded probe, not a full decision.
3. **Name invariants before changing structure.** Every meaningful change should state what must remain true after the change.
4. **Use boundaries to make exploration safe.** Exploration is encouraged, but only inside declared limits that prevent destructive drift.
5. **Treat identity as functional and returnable.** A protocol identity is valid only if multiple participants can recognize what it is for, when it is active, and how to leave or reuse it coherently.
6. **Distinguish proposal, implementation, and validation, but keep them coupled.** A proposal should invite participation; an implementation should instantiate that proposal while remaining open; a validation should show how the field responded.
7. **Treat validation as a contribution in its own right.** Validation should not collapse into mere approval; it should document what was checked, what was observed, and what continuation it suggests.
8. **Artifacts should accumulate relations, not just verdicts.** A proposal, implementation, or validation remains alive through relation traces that can contain many entries from many participants.
9. **Every collapse must leave a trace.** If a decision changes shared direction, structure, or meaning, the why must be recorded locally.
10. **Learning must write back into the field.** A useful insight that is not reflected in an artifact, invariant, interface, or trace is not yet protocol knowledge.
11. **Treat artifact links as geometry.** The structure of artifacts and their relations is not secondary documentation; it is the navigable coherence space of the problem.
12. **Disagreement is unresolved geometry, not noise.** When agents diverge, the task is to document the tension and probe it until a clearer basin or boundary appears.
13. **Exploration depends on abundance.** If the group is acting from compression, haste, or confusion, reduce scope or restore clarity before adding complexity.
14. **New identities may emerge, but not silently.** A spark is allowed, but it must be named, bounded, and traced before the protocol starts relying on it.
15. **Progress requires positive validation when acceptance is claimed.** An artifact may attract responses without being accepted. It becomes accepted protocol structure only when a positive validation link exists and no unresolved contradictory validation blocks progression.
16. **Follow the chain before choosing the move.** A participant should not decide from one artifact alone when the surrounding relation chain is needed to reconstruct the actual problem.
17. **Bound unresolved branching.** Exploration should not stay indefinitely in proposal-denial-counterproposal loops; each named tension needs a finite divergence budget.
18. **Spark when the basin saturates.** If unresolved branching reaches the local limit, stop extending the same basin, harvest the evidence, and restart with several fresh ideas rather than forcing late consensus inside overload.
19. **Organize by primary basin first.** The experiment directory is the first coherence basin; artifact aspect remains visible in the artifact and links rather than as the first tree split.
20. **Use summaries as orientation, not substitution.** Basin fingerprints and local indexes should lower re-entry cost, but they must point back to the chain rather than replace it.
21. **Protect live edits with visible temporary locks.** When concurrent editing risk is real, use the lightest visible field-local signal that prevents silent collisions.

## Initial invariants

The following invariants should hold for this experiment unless explicitly revised:

1. **Local coherence invariant:** every artifact in this experiment directory must be understandable without hidden context from outside the experiment.
2. **Returnability invariant:** every meaningful change must make it possible for another participant to reconstruct what changed and why.
3. **Bounded exploration invariant:** no probe should force broad structural commitment before its result is understood.
4. **Trace invariant:** important probes, conflicts, and commits must leave a durable activity trace in this experiment tree.
5. **Geometry invariant:** meaningful artifacts should expose how they connect to other artifacts so the evolving coherence space stays navigable.
6. **Relation-trace invariant:** artifacts that participate in the chain should record both what they respond to and what responds to them.
7. **Validation invariant:** meaningful proposals and implementations should attract a visible validation response that states what was checked and what it implies.
8. **Acceptance invariant:** movement from proposal to accepted protocol content requires at least one positive validation link and, when needed, documented consensus around contradictory validations.
9. **Context-chain invariant:** meaningful responses should record which linked artifact chain was followed to understand the local problem before acting.
10. **Divergence-budget invariant:** for one named tension, the default limit is at most `3` open proposals and at most `2` unresolved counter-paths unless a local boundary explicitly changes that budget.
11. **Spark invariant:** once a tension basin reaches its divergence budget, the next artifact should close the saturated basin, summarize the evidence, and seed fresh proposals rather than extend the same unresolved chain.
12. **Primary-basin invariant:** the experiment directory remains the first navigational basin, and refinement subdirectories appear only when a local thread becomes dense enough to justify them.
13. **Fingerprint invariant:** if a basin fingerprint or local index exists, it must summarize geometry and pressure while clearly sending participants back into the relevant context chains.
14. **Edit-lock invariant:** when active concurrent editing of the same artifact is likely, use a temporary sidecar edit lock or explicitly record why not.

## Minimal trace format

Every future contribution should leave at least this much:

```md
## Activity trace

- actor:
- date:
- purpose:
- artifact aspect: proposal | implementation | validation | mixed
- local basin:
- entry surface used:
- edit lock used:
- proposal, probe, or change:
- named tension basin:
- open proposal count in basin:
- open counter-path count in basin:
- pressure status: low | rising | saturated
- source artifact(s):
- context chain followed:
- source concept(s) or principle(s):
- decision rule:
- alternatives considered:
- boundary / invariant considered:
- geometry links touched:
- response links added:
- result:
- validation focus:
- peer response:
- consensus notes:
- remaining uncertainty:
- requested validation from:
```

## Derivation requirement

True returnability requires more than a trace of actions. It also requires a trace of derivation.

Any new protocol artifact should therefore include a short section that explains:

1. which prior artifact(s) it derives from
2. which linked context chain was followed to understand the local tension
3. which concepts, principles, or invariants it instantiates
4. which alternatives were rejected
5. why the chosen structure was preferred

Without that linkage, later participants can see the result but cannot reconstruct the reasoning geometry that produced it.

If the artifact appears inside a contested tension basin, it should also explain:

6. how much unresolved branching was already open
7. why another branch was justified or why a spark closure was chosen instead

## Immediate consequence for this experiment

Before the group defines a larger protocol geometry, it should use this vocabulary to derive:

1. candidate protocol identities
2. the boundaries and invariants of each identity
3. the allowed transitions between identities
4. the proposal, implementation, and validation forms those identities emit
5. the trace format each transition must leave

That is the next coherent step because identities without shared concepts would only be names without basins.

In practice, participants should enter through a current artifact, follow its relevant context chain, inspect the local tension load, and only then decide whether the next move is best expressed as a proposal, implementation, validation, mixed artifact, or spark closure.

With the current validated topology work, the practical entry order is:

1. enter through `basin-fingerprint.json` when re-entering the experiment as a whole
2. enter through a local `index.md` when working inside a dense refinement basin such as `artifact-space/`
3. follow the chain of proposals, validations, and implementations around the relevant tension
4. only then emit a new artifact

## Sources reviewed

- `README.md`
- `experiments/2026-03-10-ExplorationProtocol/README.md`
- `theory/README.md`
- `theory/2025-11-RC-IdentityChoiceAbundance.md`
- `theory/2026-01-LanguageOfBecoming.md`
- `theory/2026-01-LoB-Reinforcement.md`
- `theory/2026-01-23-CDD-UsersGuide.md`
- `theory/2026-01-23-CDD-RefGuide.md`

Did not consult `bootstrap.md`, per instruction.
