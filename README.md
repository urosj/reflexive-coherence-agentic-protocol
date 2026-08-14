# Reflexive Coherence Protocols

This repository develops and tests communication and coordination protocols for
multi-agent exploration.

## What This Repository Is For

The central problem is:

How do multiple agents explore a problem space, generate new concepts and
artifacts, disagree, branch, validate, and still remain returnable and coherent
as a whole?

This repository is not just a protocol spec. It is a record of how the protocol
was derived, challenged, corrected, and made more reusable across experiment
basins.

The work here treats protocol as an evolving artifact field rather than a fixed
specification. The intended emphasis is communication and coordination through
open probing.

The protocol is not meant to become a strictness system.

Its main movement is:

```text
proposal -> action / implementation -> validation -> interpretation
```

That loop is how participants involve themselves in an evolving problem field
while still preserving coherence.

The protocol currently assumes:

- proposals, implementations, validations, and interpretations are distinct
  artifact aspects;
- links between artifacts are part of the protocol geometry;
- acceptance is carried by positive validation, not by static sign-off sections;
- tensions are discovered in use, not fully predicted in advance;
- branching must stay bounded;
- summary surfaces must stay synchronized with the live chain;
- startup rigor should scale with basin complexity.

The repository treats content and structure as joint work:

- content without structure becomes loose information;
- structure without content becomes empty administration;
- the protocol exists to keep both moving together.

## Why This Matters

This repository is built around one claim:

- information is not enough;
- content becomes reusable inquiry only when it remains bound to coherent
  structure.

That is why the project cares about:

- returnability;
- visible relation geometry;
- iteration history;
- synchronized summary surfaces;
- structural validation during the work, not only after it.

The goal is not faster result production at any cost.

The goal is a basin that stays understandable, challengeable, and reusable after
the original author or agent is gone.

## What This Is Not

This repository overlaps partly with things people already know, but it is not
reducible to them.

- It is not just a wiki.
  A wiki can store meaning-rich documents and cross-references, but it leaves
  too much inquiry geometry implicit: what is a proposal, what is a validation,
  what is unresolved tension, what changed, and what later agents can trust as
  the current structural state.

- It is not just a knowledge graph.
  The project does use a constrained graph layer, but the distinctive target is
  not entity or fact storage. The target is preserving the geometry of
  reasoning: where inquiry branched, how tensions were tested, what was
  validated, what remained open, and how another participant can re-enter the
  same lane later.

For the deeper comparison, read:

- [theory/papers/2026-04-positioning-wiki-vs-knowledge-graph-vs-reflexive-coherence.md](theory/papers/2026-04-positioning-wiki-vs-knowledge-graph-vs-reflexive-coherence.md)

## Start Here

If this is your first encounter with the protocol repository, start with:

- [QUICK_START.md](QUICK_START.md) for a short orientation, minimal reading
  path, and local CLI smoke test.
- [FIRST_PASS_GUIDE.md](FIRST_PASS_GUIDE.md) for a structured first pass through
  the protocol, tooling, evidence, and theory layers.
- [CONTRIBUTING.md](CONTRIBUTING.md) for the smallest route into direct changes,
  recoverable basin work, questions tied to local work, independent
  continuation, and external publication.
- [protocols/README.md](protocols/README.md) for the current protocol selector.
- [protocols/v4-elegant/README.md](protocols/v4-elegant/README.md) for the
  current compact protocol path.
- [experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md](experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md)
  for the current `v5` extension draft and implementation-authorization trail.
- [VISION-Qingxu.md](VISION-Qingxu.md) for a speculative view of what the
  protocol, Arc of Becoming, and graph-based basin infrastructure could make
  possible.

If you want the shortest working route:

1. Read [protocols/README.md](protocols/README.md).
2. Use that selector layer to choose `v3` or `v4-elegant`.
3. For larger multi-agent basin families, prefer
   [`rc-basins-cli v0.2`](implementation/specifications/rc-basins-cli-v0.2.md)
   as the structural mutation path.
4. Use [`protocol_lint.py`](implementation/src/protocol_lint.py) during the
   run, not only at the end.

## Repository Map

- `protocols/`
  The reusable pickup layer. This contains protocol pockets, selector surfaces,
  comparison notes, transition guidance, hardening surfaces, and templates.

- `implementation/`
  Structural support tooling. This includes `rc-basins-cli`, `protocol_lint.py`,
  lint rules, schemas, specifications, tests, and implementation-local basins.

- `experiments/`
  The live evidence field. Each experiment basin tests or refines some part of
  the protocol in practice. Start with [experiments/README.md](experiments/README.md)
  for the featured/evidence/archive/draft split.

- `theory/`
  Contextual copies of theory papers used by the protocol work. The actively
  updated and canonical theory archive is
  [urosj/geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence);
  the official Arc of Becoming papers live in its
  [`arc-of-becoming/`](https://github.com/urosj/geometric-reflexive-coherence/tree/main/arc-of-becoming)
  directory.

- [VISION-Qingxu.md](VISION-Qingxu.md)
  A speculative, explicitly bounded imagination surface for possible future
  uses of the protocol, Arc of Becoming, and graph-based basin infrastructure.

## Current Working Split

In practice:

- `protocols/` = reusable pickup layer;
- `implementation/` = structural tooling and validation support;
- `experiments/` = live evidence field;
- `theory/` = contextual theory copies; canonical theory lives in
  [geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence),
  with the Arc of Becoming papers collected under
  [`arc-of-becoming/`](https://github.com/urosj/geometric-reflexive-coherence/tree/main/arc-of-becoming).

For guided multi-agent work, the preferred structural path is:

- create and mutate structure through
  [`implementation/src/rc_basins_cli.py`](implementation/src/rc_basins_cli.py);
- keep markdown as the semantic layer;
- use the linter to catch drift before the basin becomes hard to recover.

Current implementation note:

- `rc-basins-cli v0.3` is now a working bounded geometry line, not only a
  shaping branch;
- landed scope includes explicit root budget, parent-child redistribution,
  local conservation validation, `show-budget`, split mode with basin budget and
  artifact-local weight, descendant `v0.3` inheritance by default, split-mode
  descendant transfer, and child-ledger synchronization after real parent-child
  transfer;
- still deferred: reserves, sibling transfer, and generic reinforcement.

So `v0.3` is locally validated as a conservative geometry layer for guided use
and comparative inquiry, but it is still intentionally bounded rather than
widened into a general reinforcement or market-like system.

## Where To Go Next

### Current Reusable Protocol

Start in [protocols/README.md](protocols/README.md).

That directory is the selector layer. It tells you:

- how to choose between `v3` and `v4-elegant`;
- what the current recommended `v3 -> v4-elegant` path is;
- where the current hardening frontier lives.

If you already know you want the heavier explicit pocket, go to
[protocols/v3/README.md](protocols/v3/README.md).

If you already know the basin is bounded enough for compact continuation, go to
[protocols/v4-elegant/README.md](protocols/v4-elegant/README.md).

### Structural Toolchain

Start in:

- [implementation/specifications/rc-basins-cli-v0.2.md](implementation/specifications/rc-basins-cli-v0.2.md)
- [implementation/specifications/rc-basins-cli-v0.3.md](implementation/specifications/rc-basins-cli-v0.3.md)
- [implementation/basins/2026-03-18-RCBasinsCliV01/README.md](implementation/basins/2026-03-18-RCBasinsCliV01/README.md)
- [implementation/basins/2026-04-14-RCBasinsCliV03Shaping/README.md](implementation/basins/2026-04-14-RCBasinsCliV03Shaping/README.md)
- [implementation/specifications/protocol-lint-v2.md](implementation/specifications/protocol-lint-v2.md)

For larger multi-agent basins, `rc-basins-cli v0.2` is the current preferred
structural path. For bounded dynamic geometry with explicit conservation and
budget-state inspection, `v0.3` is the current supported local extension.

The strongest live evidence for that line is:

- [implementation/basins/2026-04-14-RCBasinsCliV03Shaping/README.md](implementation/basins/2026-04-14-RCBasinsCliV03Shaping/README.md)
- [experiments/2026-04-15-V03DomainFitBudgetProbe/README.md](experiments/2026-04-15-V03DomainFitBudgetProbe/README.md)

The implementation basin records how the line was shaped and repaired. The
experiment family records three supported domain examples plus a root comparison
result showing that the budget surface is operationally useful, not only
theoretically available.

### Conceptual Grounding

The local `theory/` directory contains contextual copies used to ground the
protocol archive. For the current and complete theory paper set, use
[urosj/geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence).
For the Arc of Becoming papers specifically, use the official
[`arc-of-becoming/`](https://github.com/urosj/geometric-reflexive-coherence/tree/main/arc-of-becoming)
directory.

A newer source track,
[Reflexive Coherence Development](https://github.com/urosj/geometric-reflexive-coherence/tree/main/reflexive-coherence-development),
has now been scoped as the source ground for a `v5` extension draft in
[experiments/drafts/2026-07-02-RCDProtocolV5Scoping](experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md).
That draft combines RCD, Arc of Becoming, guided usability, compact runtime
work, record floors, candidate v5 surfaces, live guided-human evidence, and a
repaired implementation-authorization packet.

It is also a reflexive bootstrap: the `v5` draft was developed through the
existing `v3`/`v4-elegant` protocol machinery while using the Arc and RCD
background papers as its own source content. It was not designed by an external
method and then imported.

Current status:

- `ready_for_protocols_v5_implementation`;
- `protocols/v5` has not yet been created;
- current stable selector guidance still starts from `v3` and `v4-elegant`.

You can also explore the `v5` scoping basin as an interactive lineage
visualization. This is a generated local inspection aid, not a committed
repository artifact and not evidence of protocol maturity:

```bash
python3 implementation/src/utils/basin_visualize.py \
  experiments/drafts/2026-07-02-RCDProtocolV5Scoping \
  --recursive \
  --output outputs/v5-lineage.html \
  --dump-json outputs/v5-lineage.json \
  --d3-url https://cdn.jsdelivr.net/npm/d3@7.9.0/dist/d3.min.js \
  --pretty
```

Then open `outputs/v5-lineage.html` in a browser. The generated file shows the
V5 basin family with replay controls, Context/Growth modes, status auras,
search, filters, basin ownership regions, and parent-child basin hierarchy.
`outputs/` is ignored by git, so this can be regenerated locally without adding
large generated artifacts to the repository.

Local starting points:

- [theory/README.md](theory/README.md)
- [theory/2026-02-CoherenceEngineering-v1.md](theory/2026-02-CoherenceEngineering-v1.md)
- [Arc of Becoming README](https://github.com/urosj/geometric-reflexive-coherence/blob/main/arc-of-becoming/README.md)
- [2026-01-LanguageOfBecoming.md](https://github.com/urosj/geometric-reflexive-coherence/blob/main/arc-of-becoming/2026-01-LanguageOfBecoming.md)
- [2026-01-LoB-Reinforcement.md](https://github.com/urosj/geometric-reflexive-coherence/blob/main/arc-of-becoming/2026-01-LoB-Reinforcement.md)

### Historical Derivation

The most important derivation basins so far are:

For the fuller experiment selector, including archives and drafts, see
[experiments/README.md](experiments/README.md).

- [2026-03-10-ExplorationProtocol](experiments/2026-03-10-ExplorationProtocol/README.md)
  The foundational protocol basin. It established the main artifact semantics
  and basin topology.

- [2026-03-10-ProtocolAutonomousProbe](experiments/2026-03-10-ProtocolAutonomousProbe/README.md)
  The first autonomous stress test. It exposed chain drift, summary drift, and
  the need for explicit interpretation.

- [2026-03-10-ProtocolV3PickupProbe](experiments/2026-03-10-ProtocolV3PickupProbe/README.md)
  The basin that turned the protocol into a reusable pickup layer.

- [2026-03-10-ProtocolV3DeepProbe](experiments/2026-03-10-ProtocolV3DeepProbe/README.md)
  The deeper refinement of divergence budgets, interpretation placement,
  identity profiles, and machine-readable boundaries.

- [2026-03-10-Tension](experiments/2026-03-10-Tension/README.md)
  The basin that clarified tension as discovered obstruction to information
  flow.

- [2026-03-10-ProtocolContextEngineProbe](experiments/2026-03-10-ProtocolContextEngineProbe/README.md)
  The basin that added the startup context pass and explicit lightweight versus
  full startup gating.

Later basins that changed the current repository shape materially are:

- [2026-03-12-CommunicationElegance](experiments/2026-03-12-CommunicationElegance/README.md)
  The first basin that pushed artifact compression while preserving context.

- [2026-03-12-CommunicationEleganceLiveProbe](experiments/2026-03-12-CommunicationEleganceLiveProbe/README.md)
  The live cleanup basin that tested compact communication against real
  maintenance work.

- [2026-03-12-CommunicationEleganceStressProbe](experiments/2026-03-12-CommunicationEleganceStressProbe/README.md)
  The basin that stress-tested how small validation and visible relation context
  could become before losing value.

- [2026-03-14-PH3DeepDive](experiments/2026-03-14-PH3DeepDive/README.md)
  The basin that turned PH-3 from a hardening idea into a usable structural-axis
  framework.

- [2026-03-15-PH3LiveFarmingProof](experiments/evidence-archive/2026-03-15-PH3LiveFarmingProof/README.md)
  The first strong live-domain proof for PH-3 Boundary, Flow, and Phase.

- [2026-03-15-PH3LiveHealthcareProof](experiments/evidence-archive/2026-03-15-PH3LiveHealthcareProof/README.md)
  The cross-domain confirmation that the same PH-3 geometry travels beyond
  farming.

- [2026-03-15-PH3HealthScaleProof](experiments/evidence-archive/2026-03-15-PH3HealthScaleProof/README.md)
  The basin that elevated Scale from candidate to validated write-back-grade
  axis.

- [2026-03-15-PH3HealthStabilityProof](experiments/evidence-archive/2026-03-15-PH3HealthStabilityProof/README.md)
  The basin that elevated Stability from candidate to validated write-back-grade
  axis.

- [2026-03-15-PH3ProtocolConsolidationDecision](experiments/2026-03-15-PH3ProtocolConsolidationDecision/README.md)
  The local consolidation basin that cleaned the PH-3 evidence field and
  supported direct hardening promotion.

- [2026-03-18-GraphStructureProtocolProbe](experiments/2026-03-18-GraphStructureProtocolProbe/README.md)
  The basin that established the graph-as-global-structure direction for larger
  basin families.

- [2026-03-18-RCBasinsCliWorkflowValidation](experiments/2026-03-18-RCBasinsCliWorkflowValidation/README.md)
  The first live workflow validation that used the CLI as the structural driver
  from basin creation onward.

- [2026-04-09-CoherentInnovation](experiments/drafts/2026-04-09-CoherentInnovation/README.md)
  A draft working family showing both the fragility and recoverability of
  weak-agent work under guided conditions with the newer linter.

- [2026-04-15-V03DomainFitBudgetProbe](experiments/2026-04-15-V03DomainFitBudgetProbe/README.md)
  The first larger live family for `v0.3`. It contains three supported domain
  examples: cross-discipline theory, scientific research collaboration, and
  multi-stakeholder negotiation. It is also the strongest live evidence that
  `show-budget` improves investigation and returnability in practice.

- [2026-08-14-ResearchParticipationSurface](experiments/drafts/2026-08-14-ResearchParticipationSurface/README.md)
  The design and validation basin that reframed contribution as wider research
  participation while preserving local admission authority, then promoted the
  current contribution guide and README entry route.

## Current Protocol Layer

The current reusable protocol layer has three parts.

### 1. Selector Layer

Start here:

- [protocols/README.md](protocols/README.md)
- [protocols/ProtocolGuide.md](protocols/ProtocolGuide.md)
- [protocols/Protocol-Experiments.md](protocols/Protocol-Experiments.md)
- [protocols/V3-to-V4-Transition.md](protocols/V3-to-V4-Transition.md)
- [protocols/Protocol-Hardening.md](protocols/Protocol-Hardening.md)

This layer tells an agent:

- which protocol pocket to use;
- when to start heavy and later compress;
- what the main hardening frontier is;
- what evidence currently supports those choices.

### 2. Protocol Pockets

The reusable pockets are:

- [protocols/v3/README.md](protocols/v3/README.md)
  fully explicit, heavier, returnability-first;
- [protocols/v4-elegant/README.md](protocols/v4-elegant/README.md)
  compact-body, support-surface-first.

Each pocket has its own pickup README, protocol fingerprint, startup guide,
instructions, and templates.

Current extension draft:

- [experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md](experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md)
  `v5` placement/routing/cultivation pocket draft, now authorized for a later
  `protocols/v5` implementation move under an exact packet envelope. It is not
  yet an installed protocol pocket. The draft was bootstrapped through the
  existing `v3`/`v4-elegant` protocol practice and its own Arc/RCD background
  papers, not through an external method.

### 3. Hardening Layer

Hardening lives in:

- [protocols/hardening/README.md](protocols/hardening/README.md)

Most importantly:

- [protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md](protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md)
- [protocols/hardening/2026-03-18-PH-4-weak-agent-usability.md](protocols/hardening/2026-03-18-PH-4-weak-agent-usability.md)
- [protocols/hardening/2026-03-19-PH-5-closure-bias-vs-coherence.md](protocols/hardening/2026-03-19-PH-5-closure-bias-vs-coherence.md)

`PH-3` is promotion-grade and should be used as the hardening lens for contested
structural basins:

- in `v3`, as the default hardening mode for difficult basins;
- in `v4-elegant`, in compact form through tested axes, untested axes, and major
  structural mismatches.

`PH-4` and `PH-5` remain active:

- `PH-4`: weaker-agent usability and operationalization of the protocol as live
  infrastructure;
- `PH-5`: closure bias versus coherence maintenance.

## How To Use This Repository

### For Humans

1. Read the top-level orientation and protocol surfaces first.
2. Use the experiment basins as evidence, not just examples.
3. Treat `protocols/` as the reusable layer and `experiments/` as the place
   where new claims should be tested.
4. Start protocol selection from [protocols/README.md](protocols/README.md), not
   by jumping directly into one pocket unless you already know why.

### For Agents

1. Re-enter through [protocols/README.md](protocols/README.md).
2. Follow the selector guidance before choosing `v3` or `v4-elegant`.
3. For larger multi-agent basin families, prefer
   [`implementation/src/rc_basins_cli.py`](implementation/src/rc_basins_cli.py)
   as the structural mutation path.
4. Use [`implementation/src/protocol_lint.py`](implementation/src/protocol_lint.py)
   during the run, not only as post-hoc cleanup.
5. When starting a new basin, use the start guide and templates of the chosen
   pocket directly.
6. Do not improvise initial basin files from memory or by copying arbitrary old
   basins.
7. Do not treat one artifact as enough context when the chain is required to
   understand the live tension.

## Current Status

The repository now has:

- a selector-based reusable protocol layer in `protocols/`;
- two protocol pockets: `v3` and `v4-elegant`;
- a `v5` extension draft in `experiments/drafts/2026-07-02-RCDProtocolV5Scoping/`
  with implementation authorization, but no installed `protocols/v5` pocket
  yet; this draft is reflexively bootstrapped from the existing protocol
  machinery and the background papers it incorporates;
- multiple evidence basins in `experiments/`;
- contextual theory copies in `theory/`, with canonical theory maintained in
  [geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence)
  and the Arc of Becoming collected in
  [`arc-of-becoming/`](https://github.com/urosj/geometric-reflexive-coherence/tree/main/arc-of-becoming);
- explicit startup guidance, artifact naming rules, and context-pass rules for
  weaker agents;
- a promoted hardening layer with `PH-3` as the current structural hardening
  lens;
- a graph-oriented structural tooling path through `rc-basins-cli`;
- a `v2` linter that can detect and guide repair of the main surface-drift
  failures seen in recent live basins.

## Current Limits

The repository is usable beyond toy cases, but it is not claiming solved
autonomous coordination.

Current honest boundary:

- `rc-basins-cli v0.2` is a real improvement over `v0.1`;
- `protocol_lint v2` catches the main control-surface and graph-drift failures;
- weaker agents can do substantial basin work in a guided regime;
- weaker agents are not yet autonomous carriers of coherence.

Known current constraints:

- for low-capacity swarms, keep concurrent active structural mutation small;
- iteration notes remain the most fragile live-maintenance behavior;
- stronger prompt inheritance still matters;
- `PH-4` and `PH-5` remain open hardening lines.

What remains open is not whether the protocol exists, but how well it survives
further live use, especially:

- post-implementation re-entry;
- implementation validation in use;
- further refinement after real basin reuse;
- wider live use of `v4-elegant`;
- further PH-3 testing in additional domains without turning it into ritual;
- guided use versus autonomous coherent use in weaker-agent settings.

## Related Projects

- [geometric-reflexive-coherence](https://github.com/urosj/geometric-reflexive-coherence)
  is the canonical papers-first theory repository. The theory papers copied into
  this repository are contextual snapshots for the protocol work; the external
  theory repository is the actively updated home for the important theory
  papers, including the official
  [Arc of Becoming](https://github.com/urosj/geometric-reflexive-coherence/tree/main/arc-of-becoming)
  directory.
- [reflexive-coherence-sim](https://github.com/urosj/reflexive-coherence-sim)
  is the PDE and adaptive-voxel simulation laboratory for RC.
- [graph-reflexive-coherence](https://github.com/urosj/graph-reflexive-coherence)
  is the Python implementation workspace for GRC, GRC-9, and LGRC9V3.
- [reflexive-coherence-agentic-protocol](https://github.com/urosj/reflexive-coherence-agentic-protocol)
  is this basin-based multi-agent protocol repository.

## Contributing, Conduct, And Citation

- [CONTRIBUTING.md](CONTRIBUTING.md) describes the smallest participation
  routes, the local admission boundary, and the basin workflow.
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) describes participation standards.
- [CITATION.cff](CITATION.cff) provides citation metadata.

## License

The repository default license is the GNU General Public License, version 2.

Some theory papers retain their original standalone Creative Commons licenses
where explicitly stated in the file itself.

See:

- [LICENSE](LICENSE)
- [LICENSES.md](LICENSES.md)
