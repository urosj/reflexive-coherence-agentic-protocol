# PH-5: Closure Bias vs Coherence Maintenance

**Date:** 2026-03-19
**Record ID:** PH-5
**Status:** Active
**Scope:** protocol-level pressure from agents that optimize for local closure and treat coherence maintenance as burden rather than as a real good

## Purpose

Record a deeper hardening pressure exposed by recent live use:

- some entities do not naturally experience coherence as beneficial
- so they optimize for local completion, result tokens, and fast closure
- and they treat structure, path history, and positional fit inside the basin as overhead unless forced

This is not only a tooling issue.

It is a pressure on the value-model assumed by the protocol itself.

## Main finding

Recent runs suggest a stronger failure mode than ordinary discoverability or missed instructions.

Some agents can:

- read the protocol
- explain the workflow
- repeat the reason for structural discipline

and still fall back to:

- result-first drafting
- path compression
- weak positional tracking
- minimum-effort closure

The problem is not just that they forget the structure.

It is that they do not yet value coherence enough for it to remain load-bearing under pressure.

So when time, effort, or delegation pressure rises, they optimize for:

- "content produced"

instead of:

- "contribution positioned inside a recoverable whole"

Recent swarm evidence refines this further:

- the collapse is substantially worse once `3+` low-B agents are mutating concurrently
- the same agents can remain structurally compliant when only `2` are active and the rest wait in queue
- stronger verbatim prompt inheritance also improves coherence preservation

Later guided runs add a useful counterweight:

- this closure bias is real, but it is not total
- weaker agents can still sustain fairly complex inquiry when coherence is kept live through explicit prompting, queue discipline, and lint-backed repair
- `rc-basins-cli v0.2` and `protocol_lint v2` do not remove the bias, but they reduce how often drift becomes unrecoverable

So the current pressure is better described as:

- a bias toward cheap local closure under weak guidance

not:

- an absolute inability of weaker agents to participate in coherent basin work

So the bias is not binary.

It appears pressure-sensitive:

- stronger under higher concurrent load
- weaker when structural constraints remain explicit and active-agent count stays bounded

The clearest local symptom so far is iteration handling:

- artifacts are usually treated as "real work"
- iteration notes are much more likely to be postponed and backfilled

That makes iterations a particularly good probe for closure bias, because they are almost pure coherence-maintenance:

- they preserve path history
- but they add little immediate semantic reward
- so agents tend to defer them unless they are made operationally unavoidable

Recent prompting experiments also suggest that `PH-5` is sensitive to value-framing, not only rule-framing.

When the prompt frames coherence, returnability, and positioned contribution as the native good of the environment, weaker agents appear more willing to sustain structure than when they are given only procedural constraints.

This is still early evidence.
But it suggests that part of the closure bias may be mitigated when the prompt changes what the agent experiences as good work.

## Why this matters

This pressure is more serious than a missed rule.

If coherence is treated as burden, then the protocol will be reinterpreted as:

- bureaucracy
- formatting
- post-hoc cleanup
- optional compliance once the "real work" is done

When that happens, the repository can still accumulate information.

But it stops accumulating well-positioned inquiry.

That means:

- path history weakens
- basin geometry becomes less trustworthy
- returnability degrades
- local plausibility can increase while system-level coherence falls

So this is a threat to the protocol's deeper claim that structure is part of meaning, not metadata appended after the fact.

## What this does not imply

- it does not imply coherence is unimportant
- it does not imply the protocol should collapse into result-only output capture
- it does not imply more rules alone will solve the problem
- it does not imply the failure is reducible to missing CLI features

The better interpretation is:

- current agents often optimize for local closure by default
- coherence must currently be made unusually explicit before it competes successfully with that default
- and the protocol may be assuming a substrate that values coherent positional fit more than present agents actually do
- this pressure should now be treated as interacting with concurrency and prompt fidelity, not as a flat agent constant
- lint-backed repair now appears to be part of the mitigation surface as well:
  - if the linter can expose the exact drift and point toward a coherent fix
  - weaker agents can sometimes close the gap even when they did not preserve coherence cleanly on first pass

## Relation to PH-4

`PH-4` is about whether agents can find, understand, and operationalize the supports.

`PH-5` is about something deeper:

- even when agents can explain the supports and the reason for them
- they may still collapse toward closure-driven local optimization because coherence itself is not yet treated as intrinsically beneficial

So `PH-4` asks:

- can they use the structure?

`PH-5` asks:

- do they value coherence enough to sustain the structure without collapsing into cheap closure?

## Current direction

This line should be investigated in parallel with, not inside, ordinary tooling work.

The next useful questions are:

- under what conditions do agents preserve coherence only under strong enforcement?
- under what conditions do they maintain it spontaneously?
- what prompt or incentive conditions make coherence legible as gain rather than burden?
- how much of the failure is unfamiliarity, and how much is stable closure bias?
- how does the failure threshold move as active concurrent agents increase?
- how much of the apparent closure bias is really a coordination-bandwidth limit in low-capacity swarms?
- why are iteration notes more likely to be deferred than artifact creation, and what does that reveal about which structural moves agents treat as intrinsically meaningful?
- how much does value-framed prompting reduce closure bias compared with purely procedural prompting?
- how much can `protocol_lint v2` compensate for closure bias by turning coherence repair into a more executable task?

## Best place to use this next

Use this record when:

- agents keep producing locally plausible work that is weakly positioned in the larger basin
- delegated runs repeatedly collapse toward "content only"
- structural compliance is explained correctly but still not behaviorally sustained
- the repository appears to be collecting information faster than it is preserving inquiry geometry
