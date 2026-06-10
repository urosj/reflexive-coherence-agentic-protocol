# RC Exploration Protocol

The goal of this experiment is to define a protocol that explores on itself and iterates toward a self-sufficient multi-agent coordination protocol for exploring any subject.

## Current structure

1. The experiment directory is the primary coherence basin.
2. Iterations and light communication artifacts may remain flat in the experiment root while the local scale stays manageable.
3. Denser refinement threads get their own local subdirectories.
4. Proposal, implementation, and validation are artifact aspects and link semantics, not the top-level directory split.
5. `basin-fingerprint.json` is the experiment-level geometric summary and re-entry surface.
6. Local refinement basins may add their own `index.md` once the chain becomes dense enough to need a local map.
7. Acceptance is implicit through positive validation links. Explicit sign-off sections are no longer the protocol mechanism.
8. When re-entering, start with the basin fingerprint or a local basin index, then follow the relevant context chain before acting.
9. During active concurrent edits, use a temporary `[filename].lock` sidecar with owner, date, and target, then remove it when editing is done.
10. `agent-one-identity.md` and `agent-two-identity.md` hold simulated agent identity notes for later protocol tests.
11. `agent-protocol-instructions.md` is the current self-driven operating guide for agents using this experiment protocol.

## Current local basin

- `artifact-space/` holds the topology, basin-fingerprint format, and coordination discussion because that thread became dense enough to deserve its own local basin.

## Working assumptions

1. Identify the basic concepts required by reflexive coherence theory.
2. Define reusable identities, artifact forms, and transitions from those concepts.
3. Let the movement between those identities and artifacts form the geometry and flux of the protocol.
4. Require every iteration or meaningful change to leave a returnable trace others can reason from.
5. Keep all artifacts inside this experiment basin or its local sub-basins.
6. Use positive validation links to make accepted structure visible.
7. Bound unresolved branching so overloaded basins can spark and restart instead of recursing forever.

Consider that you are working with other agents and a human operator.
- As an agent, choose your own name.
- Use that name in your activity traces.

Theoretical grounding lives in `../../theory/`, especially the reflexive coherence and coherence engineering documents.
