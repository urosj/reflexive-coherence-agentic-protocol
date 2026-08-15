# Reflexive Coherence Protocols

This repository develops and tests basin-based protocols and structural tools
for researcher, developers and agents doing inquiry that may branch, disagree, change shape,
and still need to remain understandable later.

A **basin** is a bounded inquiry field: it preserves the proposals, actions,
validations, interpretations, relations, and unresolved state that make a piece
of work returnable. The repository contains both reusable protocol pockets and
the evidence field through which those protocols are developed.

> **Current protocol boundary:** `v3` and `v4-elegant` are installed execution
> pockets. `v5` is an installed and selectable experimental placement pocket
> around execution; it is not the default or a third peer execution regime.
> The live authority for status and entry is the [protocol
> selector](protocols/README.md).

## Choose By Your Current Need

| If you want to... | Start here |
| --- | --- |
| understand the repository in a few minutes | [Quick Start](QUICK_START.md) |
| choose and run an installed protocol | [Protocol selector](protocols/README.md) |
| follow one systematic learning path | [First Pass Guide](FIRST_PASS_GUIDE.md) |
| use the CLI, linter, schemas, or visualization support | [Implementation](implementation/README.md) |
| inspect evidence, derivation, or live drafts | [Experiments](experiments/README.md) |
| make a local change or continue the work independently | [Contributing](CONTRIBUTING.md) |
| understand why the protocol is organized this way | [Protocol Becoming](protocols/Protocol-Becoming.md) |

Each link is a sufficient first move. You do not need to complete the other
routes before using the one that fits, and deciding not to continue creates no
unfinished obligation.

## How The Repository Works

The practical core is:

```text
proposal -> action / implementation -> validation -> interpretation
```

- A proposal orients a possible continuation without owning its final meaning.
- Action or implementation makes the proposal concrete.
- Validation pressures what was attempted and records what held, failed, or
  remained uncertain.
- Interpretation names what actually appeared and what may happen next.
- Promotion is a separate explicit move from supported basin work into stable
  protocol, guidance, tooling, or another maintained surface.

This is not a fixed compliance sequence. It is infrastructure for open probing
without losing the history and relations that let another participant re-enter
the work.

The repository therefore treats content and structure as joint work:

- Markdown carries local reasoning and semantic interpretation.
- Basin graphs, indexes, fingerprints, and iteration records carry structural
  relations and continuation state.
- Structural tools can detect or prevent drift; they do not decide whether a
  claim is true, important, accepted, or ready for promotion.

This makes the repository different from a document collection or general
knowledge graph. The target is not only storing information or entities, but
preserving the geometry of inquiry: what was proposed, what challenged it,
where it branched, what changed, and what remains open. For the fuller
comparison, see [Wiki vs Knowledge Graph vs Reflexive
Coherence](theory/papers/2026-04-positioning-wiki-vs-knowledge-graph-vs-reflexive-coherence.md).

## Surfaces And Authority

The root README is an orientation surface. The linked directory indexes own
the detailed status and instructions for their layer.

| Surface | What it owns |
| --- | --- |
| [protocols/](protocols/README.md) | installed protocol selection, reusable pockets, transition guidance, hardening, prompts, and protocol-facing prototypes |
| [implementation/](implementation/README.md) | CLI and linter behavior, schemas, specifications, tests, utilities, and implementation-local basins |
| [experiments/](experiments/README.md) | live protocol evidence, derivation basins, supporting archives, and draft work |
| [theory/](theory/README.md) | contextual theory snapshots used by this repository; canonical theory is maintained elsewhere |
| [CONTRIBUTING.md](CONTRIBUTING.md) | local participation, admission, contribution, and independent-continuation routes |

If this summary and an owning surface ever differ, recheck the owning surface
before acting.

## What Exists Now

The repository uses several version domains. They should not be read as one
shared release sequence.

| Domain | Current state |
| --- | --- |
| Protocol V3/V4 execution | `v3` and `v4-elegant` are installed. V3 is the heavier, explicit, returnability-first execution pocket; v4-elegant is the compact, support-surface-first execution pocket. |
| Protocol V5 placement | [V5](protocols/v5/README.md) is implemented, installed, and selectable as an experimental placement/routing/cultivation pocket. It is not default, mature, autonomous routing, or a replacement for v3/v4-elegant. Its [scoping lineage](experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md) remains the historical derivation record. |
| `rc-basins-cli` structural regimes | CLI `v0.2` is the default structural regime for larger multi-agent basin families; CLI `v0.3` is an implemented, bounded dynamic-geometry extension for explicit local conservation and budget-state visibility. |
| Protocol linter | Linter `v2` checks structural coverage and trustworthiness across graph, index, fingerprint, README, nested-basin, PH-3, and iteration surfaces. It does not score semantic quality or make promotion decisions. |
| Hardening | PH-3 is the current promotion-grade structural-pressure lens; PH-2 has an active returnability result. PH-4 weaker-agent usability and PH-5 closure bias remain open hardening lines. |

The current protocol selector owns a layered choice. Use V5 only when the live
uncertainty is placement, pressure, cultivation, or the smallest adequate next
move. Once execution is accepted, use V3 for explicit shaping or contested and
audit-sensitive work; use V4-elegant for already-bounded compact continuation.
If the execution route is already clear, skip V5. V5 may also end in light
continuation, preservation, handoff, or closure without entering V3 or V4.

For larger basin families, `rc-basins-cli` is the preferred structural mutation
layer and Markdown remains the semantic layer. For a small basin, manual use of
the installed pocket templates may still be simpler. The [Quick
Start](QUICK_START.md) contains the local CLI smoke test; the
[implementation overview](implementation/README.md) owns current tooling
detail.

## Current Claim Boundaries

The repository has usable protocol and tooling, but it does not claim solved
autonomous coordination.

- Guided weaker agents can perform substantial basin work; they are not yet
  demonstrated as autonomous carriers of coherence.
- Templates, prompts, linters, coordinators, and graph tooling are real support.
  Success under that support is not by itself native agent or protocol
  capacity.
- Local experiments, including cross-repository work under the same
  stewardship, support local design decisions. They do not by themselves
  demonstrate independently governed distributed uptake or a stable research
  ecology.
- A basin structure makes reasoning more recoverable; it does not make the
  reasoning true.
- A CLI budget or weight is structural guidance, not truth, merit, consensus,
  currency, reward, or agent status.
- V5 implementation, installation, and selector entry are separate recorded
  crossings. Its current selectable status is not default status, maturity,
  independent uptake, or evidence of autonomous routing.

The main open pressures include post-implementation re-entry, validation in
use, broader live reuse of compact protocol practice, and weaker-agent
operation with less external support. See [protocol hardening](protocols/hardening/README.md)
and the [experiment selector](experiments/README.md) for their current evidence
and status.

## Participation And Continuation

Direct local contribution is one participation route, not the definition of
participation.

- Small, obvious corrections can remain ordinary direct changes.
- Substantive changes to protocol, tooling, public guidance, or contested
  claims should preserve their reasoning and evidence through a basin-backed
  local contribution.
- You may continue, adapt, validate, contradict, or publish the work elsewhere
  under your own governance.
- External publication does not automatically create a local record, semantic
  relation, review, endorsement, or response obligation here.
- A pull request records a local submission; maintainers govern admission and
  stable promotion.

Choose the smallest fitting route in [CONTRIBUTING.md](CONTRIBUTING.md). The
full local-state, provenance, handoff, response, and claim-boundary rules live
there rather than in this README.

## Evidence, Theory, And Wider Horizons

The protocol is evidence-backed without treating every experiment as stable
guidance. Start with [experiments/README.md](experiments/README.md) to
distinguish featured basins, supporting evidence, historical archives, and
draft work.

The methodological connection between basin practice and the Arc of Becoming
is explained in [Protocol Becoming](protocols/Protocol-Becoming.md). The local
[theory directory](theory/README.md) contains contextual snapshots. Canonical
theory is maintained in
[geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence),
including the official
[Arc of Becoming](https://github.com/urosj/geometric-reflexive-coherence/tree/main/arc-of-becoming)
and
[Reflexive Coherence Development](https://github.com/urosj/geometric-reflexive-coherence/tree/main/reflexive-coherence-development)
paper sequences.

[Research as Participation](https://github.com/urosj/geometric-reflexive-coherence/blob/5a8b01ae60165054da617db649c5a039755a18ec/docs/2026-08-ResearchAsParticipation.md)
is Draft 1 conceptual ground for participation beyond convergence into one
repository. It does not install cross-repository discovery, intake, semantic
integration, or distributed research-ecology machinery here.

For a deliberately speculative long-range view, read
[VISION-Qingxu.md](VISION-Qingxu.md). It is an orientation surface, not a
solved-system claim.

## Related Projects

- [geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence)
  is the canonical papers-first theory repository.
- [graph-reflexive-coherence](https://github.com/urosj/graph-reflexive-coherence)
  is the graph substrate and PyGRC reference-implementation workspace.
- [reflexive-coherence-agentic-ecology](https://github.com/urosj/reflexive-coherence-agentic-ecology)
  is the agentic ecology experiment, specification, and implementation program.
- [reflexive-coherence-sim](https://github.com/urosj/reflexive-coherence-sim)
  is the PDE and adaptive-voxel simulation laboratory.

## Project Information

- [Contributing](CONTRIBUTING.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Citation metadata](CITATION.cff)
- [License](LICENSE) and [licensing notes](LICENSES.md)

The repository default license is GNU GPL version 2. Some theory papers retain
their own Creative Commons license where their files state one explicitly.
