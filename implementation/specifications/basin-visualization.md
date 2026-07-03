# Basin Visualization

**Current version:** `v0.2`

**Implementation status:** `v0.2 implemented locally, reviewed against V5 smoke output`

## Purpose

This specification defines the first bounded visualization utility for basin
families.

The goal is not to create a general graph-analysis platform.

The goal is to make existing basin structure visible enough that a maintainer
can inspect:

- artifact lineage
- nested refinement structure
- validation and interpretation return paths
- load-bearing artifacts
- places where findings are promoted back up instead of disappearing inside a
  child basin

This is an implementation support utility. It reads existing graph surfaces
and emits a visual inspection artifact. It must not mutate basin structure.

## Basis

This specification follows:

- `implementation/specifications/rc-basins-cli-v0.1.md`
- `implementation/specifications/rc-basins-cli-v0.2.md`
- `implementation/specifications/rc-basins-cli-v0.3.md`
- `implementation/src/rc_basins_cli.py`
- `implementation/src/rc_basins_graph_schema_v0_1.json`
- `implementation/src/rc_basins_graph_schema_v0_2.json`
- `implementation/src/rc_basins_graph_schema_v0_3.json`
- live basin families that use `artifact-space/graph.json` plus nested
  `refinements/`

The motivating visualization need is the Artifact Lineage Graph:

- nodes are basins and artifacts
- edges are existing graph relations
- nested refinement basins remain visible as part of the same lineage
- visual weight shows influence or dependency, not truth or merit

## Current implementation state

The current `v0.2` implementation exists under:

- `implementation/src/utils/basin_visualize.py`
- `implementation/src/utils/install_visualization_assets.py`
- `implementation/src/tests/test_basin_visualize.py`

Implemented behavior:

- graph extraction from `artifact-space/graph.json`
- recursive refinement graph discovery through `refinements/`
- graph version support for `0.1`, `0.2`, and `0.3`
- graph-local id namespacing
- derived `expands-to` edges from parent basin nodes to child graph roots
- derived `contains-basin` hierarchy edges from parent basin roots directly to
  child graph roots
- hidden layout-only basin membership links in the generated HTML, used to keep
  all nodes in the same basin family physically connected without adding
  visible lineage edges or timeline events
- soft basin-path layout anchors so disconnected artifact clusters remain near
  their owning basin instead of drifting into unrelated components
- soft basin-region hulls and labels around nodes with the same
  `source_basin_path`, so ownership is visible without adding membership edges
  to the graph registry or event stream
- basin-root selection keeps member nodes visually prominent, making "which
  nodes belong to this basin" inspectable even when no source dependency edge
  connects the basin root to each artifact
- node in-degree, out-degree, and total degree metrics
- deterministic event stream with sequencing fallback metadata
- JSON dump mode through `--dump-json`
- animated HTML output through `--output`
- local D3 reference through `--d3-path`
- explicit URL reference through `--d3-url`
- self-contained mode through `--self-contained`
- D3 asset installer with pinned version and checksum verification
- no `npm`, no `node_modules`, and no committed D3 bundle
- Context and Growth replay modes
- history slider and play, pause, back, and step controls
- pan, zoom, drag, hover/click details, and legend
- active-event focus pulse
- temporal ghosting
- time-aware node radius based on visible incident edges
- status aura layer for accepted, mixed, blocker, recorded, and other statuses
- semantic `visual_status` derivation from artifact outcome language for aura
  coloring, while preserving source `status`
- selected-node direct-neighborhood highlighting
- artifact search across ids, paths, kind, status, agent, basin path, and tags
- kind and status filters
- generated metadata marker `visualization_version: "0.2"`

Current local smoke output:

- `outputs/v5-lineage.html`

`outputs/` is ignored by git. The smoke output is for local review only and is
not a repository artifact.

Current smoke target:

- `experiments/drafts/2026-07-02-RCDProtocolV5Scoping`

Current smoke result:

- 15 graph registries
- 397 nodes
- 733 visible semantic edges
- 28 derived visible hierarchy edges
- 1130 events
- 15 basin-region groups
- 382 hidden layout-only basin membership links in the generated HTML
- no warnings
- no absolute local paths in generated HTML

Current validation coverage:

- unit tests cover extraction, recursive loading, namespace collision handling,
  degree metrics, event ordering fallback, asset-installer safety, JSON output,
  and generated HTML markers
- live smoke generation verifies that a real basin family can emit browser
  output
- manual V5 smoke review verified that Context/Growth replay, connected layout,
  softened basin hierarchy, basin ownership regions, and basin-root membership
  selection are useful enough for local inspection

Current validation limit:

- browser rendering behavior is inspected manually in the generated HTML
- automated browser/canvas testing is intentionally not part of `v0.2`

## Semantic and Presentation Boundary

The utility separates graph meaning from presentation scaffolding.

Source graph relations:

- come directly from each basin's `artifact-space/graph.json`
- are emitted in JSON and HTML
- are counted as visible edges
- appear in the event stream
- can be clicked and inspected as lineage or dependency evidence

Derived visible hierarchy relations:

- are created by the visualization extractor only when recursive basin loading
  finds a parent graph node that points to a child refinement basin with its own
  graph registry
- include `expands-to` from the parent basin marker node to the child graph root
- include `contains-basin` from the parent basin root to the child graph root
- are emitted in JSON and HTML
- are counted as visible derived edges
- appear in the event stream as hierarchy events
- must be visually quiet enough that they explain basin structure without
  dominating artifact lineage

Hidden layout-only relations:

- are generated only inside the HTML runtime
- include `layout-membership` force links from each source basin root to the
  nodes whose `source_basin_path` matches that basin
- are not emitted in the JSON graph edge list
- are not counted in `edge_count`
- are not added to the event stream
- are not clickable
- exist only to prevent basin-local components from drifting into a disjoint
  visual layout

Basin-region hulls:

- are generated only inside the HTML runtime
- group nodes by `source_basin_path`
- use low-opacity filled paths and labels to show basin ownership
- update during replay, filtering, search, and selection
- must not be interpreted as dependency, validation, acceptance, maturity, or
  promotion evidence

The rule is:

> visible graph edges explain lineage or hierarchy; hidden layout links and
> basin regions explain ownership and readability only.

## Visualization program

This specification is not limited to the first implemented graph.

It defines a larger visualization program and then chooses a small `v0.1`
executable floor from that program. Later versions should extend this same
specification instead of creating a separate specification file for every
visualization increment.

### 1. Artifact Lineage Graph

Purpose:

- show structural evolution of ideas, proposals, validations, interpretations,
  implementations, and refinement basins
- make nested refinement visible
- show whether child findings return to the parent basin
- expose load-bearing artifacts by graph dependency rather than by rhetoric

Nodes:

- basin
- proposal
- implementation
- validation
- interpretation
- artifact
- external source marker, if later needed

Edges:

- `refines`
- `depends-on`
- `responds-to`
- `implements`
- `validates`
- `interprets`
- `supports`
- `contradicts`
- later optional derived relations:
  - `spawns-refinement`
  - `promotes-to`
  - `supersedes`

Visualization-derived visible hierarchy edges:

- `expands-to`
  - source: the parent graph's child basin marker node
  - target: the child graph's root basin node
  - purpose: show that a graph-local basin marker opens into a separately
    registered refinement graph
- `contains-basin`
  - source: the parent graph's root basin node
  - target: the child graph's root basin node
  - purpose: show the direct basin hierarchy in a way that remains legible when
    the marker-node path is hard to see

Visualization-only layout relations:

- `layout-membership`
  - source: a source basin root
  - target: any node whose `source_basin_path` belongs to that basin
  - purpose: keep basin-local components connected in the force simulation
  - visibility: never drawn, never exported as a semantic edge, never included
    in replay events

Primary questions answered:

- Which artifacts started a refinement branch?
- Which artifacts received validation or interpretation?
- Which child basins returned findings to the parent?
- Which artifacts became structurally central?
- Which branches are still dangling?

Visual encoding:

- color by node kind or status
- radius by citation centrality or degree
- edge color by relation type
- edge thickness by explicit graph weight, budget transfer, or relation count
- opacity by age or activity recency
- border/halo by acceptance or validation state when available
- soft basin-region hull and label by `source_basin_path`
- softened derived hierarchy edges for parent-child basin structure
- hidden layout-membership links for physical cohesion only

`v0.1` should implement this view first.

### 2. Semantic Focus Shift Graph

Purpose:

- show how basin attention changes across iterations
- make visible whether work moved from scoping to protocol shape, from details
  to synthesis, or from execution to placement
- help reviewers ask whether refinement activity is converging or drifting

Nodes or series:

- key terms and concepts
- optionally grouped concept families

Examples of concept families:

- placement
- routing
- record floor
- refusal
- redirect
- pressure
- Arc
- RCD
- v3/v4 execution
- protocol pocket
- guide card
- selector

Primary questions answered:

- Which concepts persist across many iterations?
- Which concepts spike and disappear?
- When does the basin shift from "how to operate" to "what protocol shape is
  being claimed"?
- Are implementation details crowding out the original protocol question?

Visual encoding:

- x-axis by iteration or event order
- y-axis by frequency, persistence, or centrality
- line color by concept family
- labels only for high-persistence or high-change terms

This view should not be part of `v0.1`.

### 3. Role Consensus Network

Purpose:

- show the stability and agreement pattern among validation roles
- make productive disagreement visible without treating it as failure
- expose role-specific pressure, repeated dissent, or missing perspective

Nodes:

- validation roles
- optionally the proposal or artifact being reviewed

Edges:

- agreement
- bounded disagreement
- blocker
- shared concern
- shared acceptance condition

Primary questions answered:

- Is consensus tightening or fragmenting?
- Which roles carry recurring cautions?
- Is disagreement productive and bounded, or blocking?
- Are any roles inactive or overrepresented?

Visual encoding:

- edge thickness by agreement strength
- green edge for alignment
- orange edge for mixed-positive or bounded tension
- red edge for blocker
- node size by activity level or dissent magnitude
- role authority should remain equal even when visual activity differs

This view should not be part of `v0.1`.

### 4. Constraint Tightening Graph

Purpose:

- show how loose concepts become explicit operational constraints
- track the behavior-before-schema path from examples to enum values,
  transition rules, and record floors
- expose whether constraints are tested, enforced, or still rhetorical

Nodes:

- rule
- enum
- record field
- trigger condition
- transition invariant
- example case
- replay case

Edges:

- refines
- depends-on
- tested-by
- enforced-by
- repairs
- supersedes

Primary questions answered:

- Which constraints are proposed, tested, accepted, or enforced?
- Which edge cases forced a repair?
- Which rules cover multiple cases?
- Which constraints are bloating the protocol without enough coverage?

Visual encoding:

- node state:
  - proposed
  - tested
  - accepted
  - enforced
  - superseded
- node size by test coverage or enforcement severity
- edge color by relation type
- optional small coverage counters on nodes

This view should not be part of `v0.1`.

### 5. Refinement Depth Tree

Purpose:

- show where work is happening in a basin family
- make nested basin depth and return paths visible
- reveal whether a problem has become deeply investigated or scattered

Nodes:

- basin
- refinement basin
- optional terminal finding or promotion marker

Edges:

- parent-child refinement
- returned finding
- incorporated result

Primary questions answered:

- Which subjects caused deep nesting?
- Which branches have accepted interpretations?
- Which branches still need synthesis?
- Where did findings bubble back up to a parent?

Visual encoding:

- vertical or radial depth by refinement depth
- branch color by basin family or topic
- terminal markers for accepted findings, mixed results, blockers, or promotion
- collapsed branch controls for large families

This view may be implemented before semantic focus if lineage graphs become too
dense, but it is still after the first `v0.1` lineage graph.

## Metric model

All visual metrics are interpretive aids, not protocol claims.

The universal rule is:

- large means structurally influential, dependent-on, active, or costly
- large does not mean true, mature, safe, or better

### Structural graph metrics

Default node size metric:

- citation centrality, measured as in-degree from other graph nodes

Fallback metric:

- total degree, counted as incoming plus outgoing graph edges

Optional later metrics:

- section count
- word count
- number of validations
- number of child refinements spawned
- number of parent incorporations received

Use case:

- identify load-bearing artifacts
- identify isolated artifacts
- identify refinement basins that produced returnable results

### Constraint metrics

Default node size metric for constraint views:

- coverage count, measured by number of replay or example cases the constraint
  handles

Optional later metrics:

- enforcement severity:
  - guideline
  - expectation
  - invariant
  - hard refusal boundary
- repair count
- number of dependent fields or enum transitions

Use case:

- distinguish compact high-coverage constraints from bulky low-coverage rules

### Semantic metrics

Default semantic metric:

- persistence, measured by how many iterations or events a concept appears in

Optional later metrics:

- frequency
- local term specificity
- co-occurrence degree
- transition/change rate

Use case:

- distinguish durable basin direction from one-time terminology spikes

### Role metrics

Default role metric:

- activity level, measured by validation artifact count or comment volume

Optional later metrics:

- dissent magnitude
- caution recurrence
- blocker recurrence
- acceptance-condition overlap

Use case:

- show where roles are doing work
- show where consensus is thin or mixed

Role metrics must not imply that one role has more formal authority than
another unless the source protocol explicitly says so.

### Dynamic-geometry metrics

When `v0.3` basin graphs expose budgets, weights, or transfers, visualization
may show them as a separate overlay.

Interpretation boundary:

- budget is structural attention or allocation
- weight is local guidance
- transfer is recorded movement
- none of these mean truth, importance, merit, or final value

Dynamic-geometry overlays should be opt-in because they can visually dominate
ordinary lineage structure.

### Derived Visual Status

The visualization may derive a separate `visual_status` field for display when
the source graph node status is too coarse to make aura coloring useful.

Rules:

- source `status` must remain present and unchanged
- `visual_status` must be marked as derived when it comes from artifact text or
  filename/path evidence
- derivation may use explicit outcome phrases such as validation polarity,
  returnability result, accepted-after-repair verdicts, and promotion readiness
  state
- derivation must be conservative and explainable through a short basis string
- derived visual status is an inspection aid only, not a protocol truth claim

Use case:

- make accepted, mixed-positive, repaired, not-ready, blocker, review, and
  promotion-ready regions visible even when graph registries only say
  `recorded` or `in-use`

## Event-stream model

The visualization should be able to render a basin as a sequence of events, not
only as a final graph snapshot.

The event stream should be derived from graph files, node metadata, iteration
files, and artifact timestamps where available. If precise event order is not
available, the utility should expose the ordering assumption rather than hide
it.

Event sequencing fallback:

- first use explicit timestamps when available
- then use iteration index when an artifact can be tied to an iteration note
- then use graph insertion order from `artifact-space/graph.json`
- finally use deterministic path/id ordering only as a last resort

The generated HTML metadata should record which ordering strategy was used.
If multiple strategies were mixed, it should record that mixed sequencing was
used and identify the fallback classes. The viewer should be able to tell
whether the replay is timestamped history, iteration-derived history, or only a
deterministic reconstruction.

Candidate event types:

- `node_birth`
- `edge_birth`
- `node_status_change`
- `node_weight_change`
- `node_budget_change`
- `validation_added`
- `interpretation_added`
- `refinement_spawned`
- `finding_promoted`
- `node_decay`
- `focus_pulse`

Minimum event fields:

- `event_id`
- `event_type`
- `sequence`
- `source_basin`
- `node_id`, when applicable
- `edge_id`, when applicable
- `timestamp`, when known
- `iteration`, when known
- `label`
- `explanation`

Animation should treat the graph as a time-lapse construction:

- node birth scales a node from hidden to visible
- edge birth draws an edge from source to target
- status change transitions color or border
- weight change transitions radius
- budget or transfer change updates a labeled overlay
- decay lowers opacity or saturation
- focus pulse highlights the active event while dimming unrelated context

The event stream should support replay controls:

- play
- pause
- step forward
- step backward
- jump to event
- filter by event type
- filter by basin or branch

`v0.1` should implement a basic form of this event replay for the lineage graph.
Later versions may improve event reconstruction and narrative effects, but the
first usable visualization should already let a maintainer scrub or step through
the reconstructed history.

## Narrative layer

The visualization should not only show topology. It should help a maintainer
understand the work that happened.

Useful narrative effects:

- temporal ghosting:
  - current nodes are vivid
  - older nodes fade but remain visible
  - the path of development stays legible without overwhelming the current
    state
- action particles:
  - optional animated marks along edges
  - refinement can flow parent to child
  - validation or promotion can flow child to parent
  - should be subtle and disableable
- consensus auras:
  - plain border for unvalidated
  - mixed border for mixed-positive or unresolved tension
  - soft halo for accepted consensus
  - red outline only for explicit blockers
- basin ownership regions:
  - low-opacity hulls around nodes from the same `source_basin_path`
  - labels that name the owning basin or refinement
  - visible enough to distinguish basin territories
  - quiet enough that they do not compete with nodes, auras, or active events
  - should update when replay, filters, search, or selection hide nodes
- basin-root membership emphasis:
  - selecting a basin root should keep its member nodes prominent
  - this answers "which nodes does this basin hold?"
  - it should not require adding visible dependency edges from the basin record
    to every artifact
- edge bundling:
  - optional clutter reduction for many references to the same artifact
  - should not hide relation type when the user inspects an edge
- contextual tooltips:
  - filename is not enough
  - tooltip should include intent, why the artifact exists, cost/impact hints,
    and source path when available

These are design targets, not `v0.1` acceptance requirements.

## Interaction model

The user should be able to inspect a graph without reading the raw JSON first.

Expected controls over time:

- pan and zoom
- drag nodes
- fit to graph
- filter by node kind
- filter by edge type
- filter by basin branch
- search by filename, title, agent, or concept
- toggle labels
- toggle dynamic-geometry overlay
- toggle temporal ghosting
- step through event replay
- show selected-node neighborhood
- export current view as SVG or HTML, when practical

`v0.1` includes only the controls required to inspect the first animated
lineage graph:

- pan and zoom
- node hover tooltips
- click-to-pin or click-to-show details
- history scroller or event slider
- play, pause, step forward, and step backward

`v0.2` turns the same generated HTML into a more practical inspection surface:

- search by filename/path, id, status, agent, basin path, or tags
- kind filters
- visual-status filters
- selected-node direct-neighborhood highlighting
- status auras that keep artifact kind color separate from acceptance or
  tension state
- derived visual status so auras are meaningful when graph registries only
  expose coarse states such as `recorded` and `in-use`
- soft basin-region hulls and labels by `source_basin_path`
- basin-root selection that highlights basin members as an owned set
- hidden layout-membership force links so sparse or internally disconnected
  basin contents still render as one inspectable family
- quiet `contains-basin` hierarchy links that show parent-child basin structure
  without overpowering source artifact relations
- no separate CLI visualization-version selector unless a future version breaks
  the current generated-file contract

## Version and release cadence

This single specification should absorb future visualization versions.

The implementation should not proceed as a long chain of tiny `0.x`
mechanical increments.

The intended cadence is:

- build one coherent, elegant, informative visualization release
- use it on real basin families
- observe what it actually clarifies or fails to clarify
- only then add another substantial release if usage evidence warrants it

So `v0.1` should not be a thin proof-of-machinery. It should be a complete
animated lineage-inspection experience for one graph family. Future versions
should be larger usage-driven additions, not one small mechanism at a time.

Usage-driven releases:

- `v0.1`
  - Artifact Lineage Graph
  - animated lineage inspection, not only a static graph
  - event stream derived from current graph and iteration evidence
  - history scroller with play, pause, step, and jump controls
  - replay mode toggle:
    - Context mode
    - Growth mode
  - basic node and edge birth animation
  - time-aware node radius:
    - nodes start small when they appear
    - nodes grow as their incident edges appear
    - final radius still reflects structural degree/citation centrality
  - basic focus pulse for the active event
  - basic temporal ghosting so current work is more visible than older context
  - Python stdlib extractor
  - generated HTML
  - local D3 dependency only
  - no `npm`
  - no graph mutation
- `v0.2`
  - justified by first visual review of the V5 scoping smoke output:
    animation and growth mode are useful, but dense graphs need direct
    navigation and semantic filtering
  - refined by later V5 visual review:
    visible basin hierarchy was too indirect at first, then too invasive, and
    sparse basin-local components could still render as disjoint islands
  - same CLI and same lineage graph family
  - generated HTML marks `visualization_version: "0.2"`
  - selected-node neighborhood highlighting
  - kind filtering
  - visual-status filtering
  - artifact search with first-match pan/zoom
  - consensus/status auras
  - conservative semantic `visual_status` extraction from artifact Markdown
    outcome phrases
  - visible derived `expands-to` and `contains-basin` hierarchy links for
    recursive basin families
  - hidden `layout-membership` force links so the rendered family stays
    connected without adding semantic graph edges
  - soft basin-path anchors to keep source-basin clusters near their owning
    basin
  - low-opacity basin-region hulls and labels by `source_basin_path`
  - basin-root selection highlights member nodes as an ownership set
  - visible hierarchy links are softened so ownership and parent-child
    structure do not dominate artifact lineage
  - no dynamic-geometry overlay yet
  - no edge bundling yet
- `v0.3`
  - only if the next needed view is clear from use
  - refinement depth tree or constraint tightening graph
  - optional dynamic-geometry overlays for `v0.3` basin graphs
  - branch filtering and graph-size controls
- later
  - semantic focus shift graph
  - role consensus network
  - optional static Graphviz export
  - optional Cytoscape.js backend only if the D3 surface becomes too costly for
    large interactive graph exploration

Each new version should update:

- current version field at the top of this file
- implemented feature list
- deferred feature list
- acceptance boundary
- tests and smoke replay requirements

Each new version should also record the usage evidence or review finding that
justifies another substantial visualization release.

## Coherent release boundary for v0.1

`v0.1` should be more than the minimum graph renderer, but it should still have
a hard ceiling.

The goal is:

- one useful animated inspection tool
- one graph family
- one generated HTML surface
- no commitment to a long sequence of tiny visualization increments

`v0.1` must include:

- recursive Artifact Lineage Graph extraction
- D3 force layout with pre-settled initial positions
- pan, zoom, and drag
- node size by structural degree or citation centrality
- node size changes during replay as visible incident edges accumulate
- node color by kind or status
- edge color by relation type
- hover or click details
- embedded event stream
- history scroller or timeline control
- replay mode toggle for Context vs Growth
- play, pause, step forward, and step backward controls
- active-event focus pulse
- basic node and edge birth animation
- basic temporal ghosting for older context
- visible metadata for graph count, node count, edge count, and ordering strategy

`v0.1` may include if cheap:

- basic filters for node kind and edge type
- selected-node neighborhood dimming
- replay speed control

`v0.1` must not expand into:

- multiple visualization families
- semantic topic modeling
- role consensus graph
- constraint tightening graph
- refinement depth tree
- action-particle polish
- edge bundling
- Graphviz export
- Cytoscape.js backend
- browser test automation
- a web server or packaged application

This ceiling is meant to prevent the visualization effort from becoming a long
term project while still making the first result useful enough to inspect real
basin history.

## Coherent release boundary for v0.2

`v0.2` is an inspection upgrade over the same animated lineage graph. It should
make the generated output useful on dense real basin families without changing
the repository contract or turning visualization into a separate product.

The goal is:

- one generated HTML surface that can be replayed by another clone
- better navigation through dense artifact history
- semantic inspection without implying protocol authority
- no CLI mode split until a future version has incompatible behavior

`v0.2` must include:

- [x] generated metadata field `visualization_version: "0.2"`
- [x] same command shape as `v0.1`; no required `--visualization-version`
- [x] selected-node neighborhood highlighting
- [x] kind filters
- [x] visual-status filters
- [x] artifact search across ids, paths, kind, status, agent, basin path, and
  tags
- [x] first visible search match can be centered with the search action
- [x] consensus/status auras behind nodes
- [x] semantic `visual_status` layer for aura coloring when source graph status
  is only `recorded` or `in-use`
- [x] source `status` is preserved separately from derived `visual_status`
- [x] direct derived parent-basin-root to child-basin-root hierarchy edges so
  basin lineage remains legible in dense graphs
- [x] hidden layout-only membership links keep the rendered basin family from
  becoming disjoint without treating membership as a semantic dependency
- [x] basin-path layout anchors reduce disconnected component drift while
  preserving local dependency structure
- [x] soft basin-region hulls and labels show which nodes belong to each source
  basin without making ownership look like a dependency edge
- [x] selecting a basin root highlights its member nodes as an owned set
- [x] filters, search, replay mode, and time-aware radius compose without
  changing source graph data
- [x] generated HTML remains portable and contains no absolute local paths
- [x] unit tests cover generated v0.2 markers
- [x] manual browser review of the regenerated V5 smoke output, including
  Context/Growth replay, connected layout, hierarchy visibility, and basin
  ownership regions

`v0.2` must not include:

- dynamic-geometry overlay
- edge bundling
- action particles
- branch-aware replay controls
- a new graph family
- web server, npm, bundler, or packaged application
- promotion of visual metrics into protocol claims

Deferred candidates:

- dynamic-geometry overlay if `budget`, `weight`, and transfer fields become
  common enough to inspect visually
- edge bundling if visual density remains the main inspection blocker after
  filters and neighborhood highlighting
- branch-aware replay if users inspect cross-basin ancestry more than local
  artifact neighborhoods

## Core decision

The visualization program uses one implementation-local utility:

- `basin_visualize.py`

Visualization utilities should live under:

- `implementation/src/utils/`

The specification should live under:

- `implementation/specifications/`

The browser asset install helper should also live under:

- `implementation/src/utils/`

The utility should be separate from `rc-basins-cli`.

Reason:

- `rc-basins-cli` mutates and validates basin structure
- `basin_visualize.py` reads basin structure and renders inspection artifacts
- keeping them separate avoids making visualization a structural authority
- keeping visualization files under `implementation/src/utils/` prevents the
  top-level implementation source directory from turning into a loose script
  bucket

## Tooling contract

The implementation must use:

- Python standard library for extraction, normalization, and HTML generation
- browser-side D3 v7 for interactive SVG rendering and animation
- plain HTML, CSS, SVG, and JavaScript

The implementation must not require:

- `npm`
- `node_modules`
- a JavaScript package manager
- a bundler
- a development server
- committed third-party JavaScript bundles

This is a hard portability constraint.

The repository should remain clone-portable. A user should be able to inspect
the code and decide whether to fetch the optional browser-side dependency.

## Browser dependency policy

`v0.1` may depend on D3 v7 at browser runtime, but D3 must not be committed to
the repository.

Expected local dependency shape:

- a pinned standalone `d3.min.js` distribution file
- fetched by an explicit install helper
- stored under an ignored local cache or vendor directory

Candidate local path:

- `implementation/vendor/d3/d3.v7.min.js`

Candidate install helper:

- `implementation/src/utils/install_visualization_assets.py`

The helper should:

- fetch a pinned D3 release, initially `d3@7.9.0`
- write only to the ignored local browser-asset cache
- verify the fetched asset with a recorded checksum before reporting success
- print the installed local path
- fail clearly when network access or checksum verification fails

The helper should not:

- run `npm`
- create `node_modules/`
- require shell-specific behavior beyond normal Python execution
- modify basin content
- modify generated visualization output
- silently update the pinned D3 version

The utility should support at least one explicit browser dependency option:

- `--d3-path PATH`

It may later support:

- `--d3-url URL`
- `--self-contained`

`--self-contained` should inline D3 into the generated HTML only when requested.
It should not be the default, because generated outputs may become large and
should not encourage committing third-party code by accident.

## First visualization slice

`v0.1` should implement the Artifact Lineage Graph as an animated inspection
surface.

Input:

- a basin root path
- that basin's `artifact-space/graph.json`
- optionally, descendant refinement basins under `refinements/`

Output:

- a generated HTML file

Default output should be a local file selected by the operator.

Candidate command:

- `python3 implementation/src/utils/basin_visualize.py BASIN --recursive --output OUTPUT.html --d3-path implementation/vendor/d3/d3.v7.min.js`

The generated HTML should contain:

- normalized graph data as embedded JSON
- derived event-stream data as embedded JSON
- a reference to the selected local D3 file, or inlined D3 only when explicitly
  requested
- no absolute repository paths
- no network dependency unless the operator explicitly supplied a URL

## Input model

The utility should read graph registries already produced by the basin tooling.

Supported graph versions for `v0.1`:

- `0.1`
- `0.2`
- `0.3`

For each graph file, collect:

- graph version
- basin id
- graph metadata
- nodes
- edges
- basin-local source path

When `--recursive` is used, collect descendant graph files below:

- `refinements/*/artifact-space/graph.json`

The utility should prefix or namespace node ids internally so that duplicate
artifact ids from different basin-local graphs cannot collide.

The source graph files remain authoritative. The visualization utility does not
repair, rewrite, or reinterpret them as protocol decisions.

## Visual encoding

Nodes:

- shape or color encodes node kind
- radius encodes local citation centrality or degree
- during replay, radius should be time-aware:
  - before a node appears, Growth mode hides it and Context mode shows it small
    and faint
  - when a node appears, it starts from a small readable radius
  - as related edges appear, it grows toward its final structural radius
- opacity encodes temporal recency when dates are available
- border or halo may encode validation/acceptance state when the source graph
  provides enough evidence

Edges:

- edge color encodes relation type
- edge thickness may encode graph edge weight or budget transfer when present
- `refines` edges should make parent-child basin structure easy to see

Tooltips:

- node id
- kind
- status
- agent
- date
- basin id
- basin-local path
- degree / citation count

Node size does not mean truth, quality, or maturity. It means structural
influence within the observed graph data.

## Animation model

`v0.1` should prepare for animation through an event stream and implement a
basic animated replay for the lineage graph.

The Python side should be able to derive events such as:

- `node_birth`
- `edge_birth`
- `node_status_change`
- `node_weight_change`
- `node_decay`
- `focus_pulse`

The browser side should use D3 transitions for:

- new nodes scaling in
- new edges drawing in
- node color changes
- radius changes as a node's visible degree changes
- temporal ghosting through opacity
- focused pulse on the active event

Replay should support two first-class modes:

- Context mode
  - shows the settled final graph from the beginning
  - events change emphasis, opacity, and focus over the complete structure
  - best for seeing clusters, density, and where work concentrated
  - answers: what did this basin become?
- Growth mode
  - starts with nodes and edges hidden
  - events reveal nodes and edges as the basin history advances
  - best for seeing emergence, expansion, branching, and nested refinement
  - answers: how did this basin grow?

Context mode should be the default because it gives immediate orientation.
Growth mode should be available through the generated page controls, not as a
separate output file.

The first implementation should include replay controls once the static lineage
view is reliable enough to display. It should not stop at a static graph unless
the animation layer reveals a blocker that requires a separate repair pass.

The implementation order inside `v0.1` is:

1. static interactive lineage graph
2. derived event stream
3. timeline/history scroller
4. animated event replay

Steps 1-4 are all part of the `v0.1` acceptance boundary.

## Layout model

`v0.1` should use D3 force layout first.

Reason:

- it supports interactive exploration
- it handles non-tree cross-links better than a pure tree
- it is compatible with later temporal animation

The layout should prefer stability over theatrical movement:

- once a node is placed during an animation sequence, avoid unnecessary jumps
- new nodes should appear near parents or referenced nodes when possible
- large graphs should degrade into readable clusters rather than a constantly
  reshuffling display
- before event replay begins, the force simulation should be pre-cooled or
  pre-settled, for example by running 100-200 hidden ticks, so the initial graph
  is already stable
- replay animation should show meaningful changes on a settled graph, not the
  force layout still trying to find its first shape

Graphviz may be added later as an optional static layout/export backend.

It should not be required for `v0.1`.

`v0.2` extends the layout contract for recursive basin families:

- the rendered basin family should not appear as unrelated disjoint graph
  islands when nodes still share a source basin family
- source artifact edges remain the semantic structure
- derived `contains-basin` and `expands-to` edges show parent-child basin
  hierarchy, but should have low visual weight and low force strength
- hidden `layout-membership` links may be added inside the generated HTML
  runtime from basin roots to nodes in the same `source_basin_path`
- hidden layout links should connect the force simulation without changing the
  exported graph JSON or event stream
- soft basin-path anchors may be used to reduce drift and keep each source
  basin near its hierarchy position
- basin-region hulls should be computed from currently visible nodes so
  filtering, search, Context replay, and Growth replay do not leave stale
  ownership regions on screen
- basin-region labels should name the owning basin compactly and remain
  secondary to node labels and active-event details

The intended visual hierarchy is:

1. active event and selected/search-relevant nodes
2. source artifact relations and local neighborhoods
3. status auras and node kind colors
4. basin-region ownership hulls
5. quiet derived parent-child basin hierarchy
6. hidden layout-only membership links, which are never drawn

## Version extension policy

Only the Artifact Lineage Graph is executable in `v0.1`.

The broader visualization program above is intentionally kept in this same
specification so later versions can extend the surface without creating a
fragmented specification set.

When adding a later view, the implementation should first answer:

- which basin question the view helps answer
- which graph or text surfaces provide the data
- which metrics are visual aids rather than claims
- which interaction controls are necessary for the view to remain legible
- which acceptance tests show that the view works on a live basin family

Do not implement a future view merely because it is visually attractive. Add it
when it improves basin navigation, review, synthesis, or returnability.

## Non-goals for v0.1

`v0.1` should not:

- perform topic modeling
- infer semantic truth
- score artifact quality
- replace validation or interpretation
- mutate `artifact-space/graph.json`
- mutate `basin-fingerprint.json`
- mutate `artifact-space/index.md`
- require a web server
- require `npm`
- commit D3 or any third-party JavaScript bundle
- require Graphviz, Cytoscape.js, or a browser automation stack

## Implementation plan

This plan is for one coherent `v0.1` implementation release.

It should be executed as a focused utility build, not as a long sequence of
small visualization machinery increments.

### Phase 0. Source layout and asset policy

Create or update:

- `implementation/src/utils/`
- `implementation/src/utils/README.md`
- `.gitignore`

Layout decision:

- visualization-specific utilities live under `implementation/src/utils/`
- tests remain under `implementation/src/tests/`
- downloaded browser assets live under `implementation/vendor/`
- `implementation/vendor/` is ignored by git

Acceptance checks:

- `implementation/src/utils/` exists and explains its purpose
- `.gitignore` prevents D3 bundles from being committed
- no D3 or other third-party browser bundle is committed

### Phase 1. Asset install helper

Create:

- `implementation/src/utils/install_visualization_assets.py`

Required behavior:

- fetch pinned D3 `d3@7.9.0`
- write to `implementation/vendor/d3/d3.v7.min.js`
- verify a recorded checksum before reporting success
- print the installed path
- fail clearly when network, filesystem, or checksum verification fails
- avoid `npm`, `node_modules`, shell package managers, and bundlers

Acceptance checks:

- helper can be reviewed without executing network access
- helper has a dry-run or explicit output path mode if practical
- helper refuses checksum mismatch
- helper only writes into the configured ignored vendor path

### Phase 2. Graph extraction and normalization

Create:

- `implementation/src/utils/basin_visualize.py`

Required extraction behavior:

- parse CLI arguments
- load one basin graph registry
- support `--recursive` over descendant `refinements/`
- support graph versions `0.1`, `0.2`, and `0.3`
- namespace graph-local node ids to avoid collisions
- preserve original basin id, graph version, source graph path, and basin-local
  artifact path
- compute node in-degree, out-degree, and total degree
- compute graph count, node count, and edge count metadata
- never write into the input basin

Acceptance checks:

- duplicate node ids in separate basin graphs do not collide
- missing graph files fail with a clear message
- malformed JSON fails with a clear message
- output data uses portable relative paths, not absolute repository paths

### Phase 3. Event-stream derivation

Add event derivation to:

- `implementation/src/utils/basin_visualize.py`

Required event behavior:

- derive `node_birth` events
- derive `edge_birth` events
- include enough event fields for browser-side replay
- use the documented sequencing fallback:
  - timestamp
  - iteration index
  - graph insertion order
  - deterministic path/id ordering
- embed ordering-strategy metadata in generated output
- expose mixed sequencing when more than one fallback class is used

Acceptance checks:

- synthetic timestamped graph produces timestamp ordering
- synthetic iteration-linked artifacts produce iteration ordering
- graph-only fixture produces graph insertion ordering
- fallback metadata is visible in embedded output

### Phase 4. HTML and D3 rendering

Add HTML generation to:

- `implementation/src/utils/basin_visualize.py`

Required render behavior:

- emit one local HTML file
- reference `--d3-path` by relative path when possible
- optionally support `--d3-url`
- optionally support `--self-contained`
- refuse local render mode when the D3 file is missing
- embed normalized graph data as JSON
- embed event-stream data as JSON
- include graph metadata visibly in the page
- render a D3 force-directed Artifact Lineage Graph
- pre-settle the graph before visible replay
- support pan, zoom, and drag
- show node details on hover or click
- color nodes by kind or status
- size nodes by degree or citation centrality
- color edges by relation type

Acceptance checks:

- generated HTML contains graph data, event data, and metadata
- generated HTML has no absolute repository paths
- missing local D3 path fails before writing misleading output
- the generated page can be opened as a local file

### Phase 5. Animation and history controls

Add browser-side replay behavior inside the generated HTML template.

Required interaction behavior:

- history scroller or event slider
- replay mode toggle for Context and Growth
- play and pause
- step forward and step backward
- jump to event through the scroller
- basic node birth animation
- node radius grows as incident relationships become visible
- basic edge birth animation
- active-event focus pulse
- temporal ghosting for older context
- visible current-event label or explanation

Acceptance checks:

- replay starts from a settled graph
- Context mode starts from the visible final graph
- Growth mode starts from no visible nodes or edges and reveals them through
  events
- stepping changes the visible active event
- older nodes and edges remain inspectable
- animation can be paused
- replay does not depend on a server

### Phase 6. Tests

Create:

- `implementation/src/tests/test_basin_visualize.py`

Minimum tests:

- loads a single synthetic graph
- loads nested refinement graphs recursively
- namespaces duplicate graph-local ids
- computes degree / citation counts
- derives stable event ordering with fallback metadata
- emits relative browser dependency references
- rejects missing D3 path in local mode
- emits history scroller and replay-control markup
- does not write into basin roots

### Phase 7. Live smoke render

Run the utility against one live basin family with nested refinements.

Preferred smoke target:

- `experiments/drafts/2026-07-02-RCDProtocolV5Scoping`

The smoke result should confirm:

- HTML is generated
- no absolute repository paths appear in generated HTML
- expected node and edge counts are visible in embedded data
- event count and ordering strategy are visible in embedded metadata
- visible semantic edge count remains separate from hidden layout-only
  membership links
- basin-region group count and ownership behavior are inspectable in the
  generated HTML
- missing D3 produces a clear failure
- installed D3 path produces a renderable local HTML file
- the animated replay is informative enough to inspect lineage and change

Current V5 smoke counts:

- 15 graph registries
- 397 nodes
- 733 visible semantic edges
- 28 derived visible hierarchy edges
- 1130 replay events
- 15 basin-region groups
- 382 hidden layout-only membership links
- 0 extraction warnings

## Implementation checklist

Current implementation checklist state:

- [x] `implementation/src/utils/` exists and is documented
- [x] `.gitignore` excludes `implementation/vendor/`
- [x] `.gitignore` excludes local generated `outputs/`
- [x] no third-party JavaScript bundle is committed
- [x] `install_visualization_assets.py` fetches pinned D3 without `npm`
- [x] D3 checksum verification is explicit
- [x] `basin_visualize.py` reads one graph registry
- [x] `basin_visualize.py` supports recursive refinement graph discovery
- [x] graph-local ids are namespaced
- [x] derived `expands-to` edges link parent basin nodes to child graph roots
- [x] derived `contains-basin` edges link parent basin roots directly to child
  graph roots
- [x] generated HTML adds hidden `layout-membership` force links so basin-local
  components remain connected without extra visible edges
- [x] generated HTML anchors nodes toward their `source_basin_path`
- [x] generated HTML draws low-opacity basin-region hulls for each
  `source_basin_path`
- [x] generated HTML treats basin-root selection as membership selection
- [x] node degree metrics are computed
- [x] event stream is derived
- [x] event ordering metadata is embedded
- [x] generated HTML embeds normalized graph data
- [x] generated HTML embeds event data
- [x] generated HTML references local D3 portably
- [x] generated HTML can also reference an explicit D3 URL for smoke review
- [x] generated HTML contains no absolute repository paths
- [x] generated HTML renders a force-directed lineage graph
- [x] graph layout is pre-settled before replay
- [x] pan, zoom, and drag are implemented in the generated page
- [x] hover or click details are implemented in the generated page
- [x] history scroller or event slider is present
- [x] Context/Growth replay mode toggle is present
- [x] play, pause, step forward, and step backward controls are present
- [x] node and edge birth animations are present
- [x] node radius changes over replay as visible incident edges accumulate
- [x] active-event focus pulse is present
- [x] basic temporal ghosting is present
- [x] unit tests cover extraction, recursion, namespacing, metrics, events, and
  HTML emission
- [x] live smoke render runs against the V5 scoping basin family
- [x] failure mode for missing D3 is clear
- [x] input basin files are not mutated

Current local review status:

- [x] human visual review of `outputs/v5-lineage.html` for usefulness,
  legibility, and whether Context/Growth replay communicates narrative change
- [x] human visual review of v0.2 refinements for connected basin layout,
  softened hierarchy edges, and visible basin ownership regions

## Validation boundary

`v0.1` is accepted only if:

- it reads existing graph files without mutating them
- it can render at least one real basin family
- it includes animated event replay for the lineage graph
- it exposes the ordering strategy used for the replay
- it keeps D3 out of the repository
- it requires no `npm` or `node_modules`
- generated output remains portable
- errors are explicit enough for a low-context maintainer to recover

`v0.1` is not accepted as:

- a final visualization system
- a basin analysis authority
- a replacement for `rc-basins-cli validate-structure`
- evidence that basin content is coherent

It is only an inspection aid for existing basin lineage and refinement
structure.

`v0.2` is accepted only if:

- it preserves the `v0.1` portability, no-mutation, no-`npm`, and generated HTML
  contract
- it keeps source graph `status` separate from derived `visual_status`
- it makes status auras informative without claiming truth, safety, or
  maturity
- it makes dense real basin families searchable and filterable
- it prevents recursive basin families from visually fragmenting into
  unrelated disjoint islands
- it shows parent-child basin hierarchy without letting derived hierarchy edges
  dominate the artifact lineage
- it makes source basin ownership visible through region hulls and basin-root
  membership selection
- hidden layout links remain presentation-only and are excluded from the JSON
  edge list and replay events
- generated output remains portable and contains no absolute local paths

`v0.2` is not accepted as:

- a new graph-registry schema
- proof that source graph edges are complete
- proof that basin contents are coherent
- an authority for promotion, maturity, acceptance, or protocol readiness
- a substitute for human review of the basin artifacts themselves
