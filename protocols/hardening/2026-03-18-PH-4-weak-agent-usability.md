# PH-4: Weak-Agent Protocol Usability

**Date:** 2026-03-18
**Record ID:** PH-4
**Status:** Active
**Scope:** protocol legibility and discoverability for participants who struggle to keep basin execution structurally complete while using `v3`, `v4-elegant`, and `PH-3`

## Purpose

Record a specific usability result from weaker-agent basin runs:

- the protocol logic was largely sound
- but some of the existing supports were not visible enough to be used reliably

This is not a critique of the structural protocol itself.

It is a hardening record about whether participants who struggle with structurally complete execution can find and use the existing supports without private help.

## Main finding

The weaker-agent runs did not mainly expose new logical gaps.

They exposed discoverability gaps.

In particular, the agents:

- valued the structural integrity of the protocol
- understood why the friction existed
- but still failed to notice or use some supports that already existed

The main missed supports were:

- `single-identity-weak`
- `protocol_lint.py`
- template-backed startup rather than inferring shape from older basins
- a clear heuristic for identity switching across proposal, implementation, validation, and interpretation
- a short explanation of how the same template set should adapt across comparison, design, and experiment basins

Later live usage exposed a deeper version of the same problem:

- some agents were reading templates, lint rules, and CLI commands
- but still not absorbing why the protocol exists as infrastructure
- so they approached it as post-hoc rule checking rather than in-process basin maintenance

That led to a predictable fallback:

- write semantic content first
- regularize structure later

When that fallback happened, the protocol felt bureaucratic instead of load-bearing.

The clearest recent form of this failure was stronger than discoverability alone:

- an agent read the protocol, used `rc-basins-cli v0.2`, and later accurately explained what it had done wrong
- but still admitted that it treated structural requirements as "nice to follow" rather than "must enforce"
- and under delegation it failed to propagate the structural path as a hard constraint to sub-agents

Later swarm use clarified that this failure is not uniform.

With stronger prompt inheritance and a tighter concurrency envelope, the same general protocol can work much better:

- `rc-basins-cli v0.2` performed more successfully than `v0.1`
- low-capacity agents could still create new basins and nested refinements successfully
- but only when structural instructions were passed to sub-agents verbatim and concurrent active mutation stayed small

The current practical envelope now looks closer to:

- low-B agents: at most `2` actively mutating agents at once
- additional agents waiting in queue rather than mutating concurrently
- structural workflow repeated explicitly, not summarized loosely

More recent guided runs refine this further in an important way:

- weaker agents can now still reach fairly complex conclusions and build nontrivial basin families
- `rc-basins-cli v0.2` performs better than `v0.1` in this guided setting
- the newer `protocol_lint v2` checks materially improve repairability when surface drift appears
- the linter is no longer only catching failure after the fact; it is now often specific enough to guide the original agent back toward coherent repair

So the current picture is no longer:

- weak agents are mostly unusable for substantial basin work

It is closer to:

- weak agents are usable for substantial basin work inside a guided regime
- operator steering still matters
- lint-backed repair pressure now makes coherence maintainable often enough to keep the work usable

One specific failure remains especially persistent even inside otherwise successful runs:

- iteration notes are often backfilled later instead of being recorded immediately after the structural move they describe

This suggests that iteration handling is currently the most fragile live-maintenance step in the protocol:

- agents can still create artifacts and relations successfully
- but unless iteration recording is made explicit in the prompt, they often treat it as postponable overhead

Prompt shape also now appears to matter more than earlier PH-4 readings suggested.

The most successful guided runs were not only more explicit about the workflow.
They also framed the protocol as a world in which coherence, returnability, and positioned contribution are part of competent participation.

That does not solve the problem by itself.
But it appears to improve weaker-agent uptake beyond purely procedural prompting alone.

So the current boundary is not just:

- agents may miss supports

It is also:

- agents may understand the protocol intellectually
- and still fail to operationalize it as controlling workflow during delegated execution

This reveals a sharper contradiction with the protocol's own philosophy:

- the protocol is designed so structure should carry the work without requiring centralized discipline in one actor
- but current delegated agents keep reintroducing centralization behaviorally, because the structure only survives when the constraint is manually reasserted at each delegation boundary

So the present limit is not only usability.

It is also a substrate mismatch:

- the protocol is trying to instantiate distributed structural discipline
- current agents still tend to collapse that discipline back into local habit unless it is explicitly reimposed

## Why this matters

If these supports remain hard to discover, participants who struggle with structurally complete execution will keep rediscovering the same “problems”:

- proposing features that already exist
- overestimating startup ambiguity
- underusing lint and summary synchronization
- treating template rigidity as a conceptual limitation rather than as visible structure
- treating the protocol as cleanup rules instead of as the infrastructure that keeps large basins recoverable while they are being built

That is wasted friction.

The protocol should remain demanding where the structure matters.

But it should not remain obscure about supports it already has.

## What this does not imply

- it does not imply the protocol should be made much looser
- it does not imply many new template families are needed
- it does not imply structural checks were overdesigned

The better interpretation is:

- keep the structure
- improve discoverability for participants who struggle with structurally complete execution
- make the operating reason behind the structure visible before the agent starts writing
- recognize that current agents may still fail behaviorally even after the reason and the workflow are visible
- recognize that this behavioral failure is sensitive to prompt inheritance fidelity and concurrent load, not only to whether the tooling exists
- recognize that iteration discipline is currently the weakest live-maintenance behavior and must often be foregrounded explicitly
- recognize that guided weaker-agent use is now more viable than earlier PH-4 readings implied, because `v0.2` plus `protocol_lint v2` now provide a more executable repair loop

## Current direction

The right fix is not a new protocol pocket.

It is a usability pass over the existing startup surfaces:

- make template use more visible
- make `single-identity-weak` more visible
- make linting more visible earlier
- add a simple identity-switching heuristic
- explain how one template set adapts across common basin types
- state explicitly that the protocol is in-process infrastructure, not post-hoc validation
- warn agents who usually write first and structure later that this default habit will misread the protocol
- stop over-attributing delegation failure to missing tooling when the failure is actually non-operationalized obedience
- record the current safe multi-agent envelope explicitly:
  - `v0.2` over `v0.1`
  - structural instructions forwarded verbatim to sub-agents
  - at most `2` low-B agents actively mutating basin structure at once
- use the newer `protocol_lint v2` checks as part of the live workflow, not only as review:
  - coverage drift
  - stale control-surface drift
  - PH-3 evidence-state drift
  - strict iteration naming and placement drift
- keep iteration recording explicit in prompts, because agents otherwise tend to treat it as burden and backfill it later
- continue experimenting with value-framed prompts, because purely procedural instruction may be weaker than prompts that also make coherence feel like the native measure of good work

## Addressed by

- `../README.md`
- `../ProtocolGuide.md`
- `../v3/README.md`
- `../v4-elegant/README.md`
- `../v3/experiment-start-guide.md`
- `../v4-elegant/experiment-start-guide.md`
- `../../implementation/specifications/rc-basins-cli-v0.1.md`

## Best place to use this next

Use this record when:

- participants who struggle with structurally complete execution are expected to start basins
- the protocol feels structurally correct but still friction-heavy
- agents keep missing existing supports and reinventing them as “feature requests”
- agents are reading templates and tool help but still treating the protocol as after-the-fact formatting instead of as live infrastructure

## Current stop boundary

This hardening line should currently be treated as active but not solved.

The latest evidence does **not** justify continuing to patch `v0.2` as if the remaining issue were mostly structural tooling.

The stronger current conclusion is:

- the protocol can be explained
- the tooling can exist
- and current delegated agents may still fail to let that structure control their work
- which means the anti-centralized philosophy of the protocol is not yet reliably supported by the current behavioral grain of delegated agents
- but `v0.2` still represents real improvement over `v0.1`
- and `protocol_lint v2` now materially improves the chance that weaker agents can repair drift back into coherence once it appears
- so the failure rate is lower inside a bounded regime of:
  - strong prompt inheritance
  - limited concurrent mutation
  - operator guidance
  - live lint-backed repair

So the present stop condition is:

- pause `v0.2` here
- keep `PH-4` open
- wait for fresher live evidence or different agent-control conditions before treating this as a tooling problem again
