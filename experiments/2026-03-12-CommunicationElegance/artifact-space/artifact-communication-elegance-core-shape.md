# Elegant Communication Core Shape

This experiment-local prototype says a human-authored artifact body should usually contain only:

1. `Purpose`
   What this artifact is trying to do.

2. `Move`
   The concrete proposal, implementation, validation verdict, or interpretation claim.

3. `Reasoning`
   Why this move exists, including the most important tradeoff.

4. `Open boundary`
   What is still unresolved, risky, or awaiting response.

Everything else should be questioned.

In particular, these are candidates for generated maintenance surfaces rather than body content:

- backlink lists
- status propagation
- iteration propagation
- acceptance-state synchronization
- count reconciliation
- stale-state detection

The prototype assumption is:

- local meaning belongs in the artifact body
- mechanical relation upkeep belongs in support surfaces
