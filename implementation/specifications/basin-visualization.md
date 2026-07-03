# Basin Visualization

**Current version:** `v0.1`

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

`v0.1` is an implementation support utility. It reads existing graph surfaces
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

`v0.1` should include only the controls required to inspect the first lineage
graph:

- pan and zoom
- node hover tooltips
- click-to-pin or click-to-show details
- history scroller or event slider
- play, pause, step forward, and step backward
- basic kind filtering if cheap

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

Possible usage-driven releases:

- `v0.1`
  - Artifact Lineage Graph
  - animated lineage inspection, not only a static graph
  - event stream derived from current graph and iteration evidence
  - history scroller with play, pause, step, and jump controls
  - basic node and edge birth animation
  - basic focus pulse for the active event
  - basic temporal ghosting so current work is more visible than older context
  - Python stdlib extractor
  - generated HTML
  - local D3 dependency only
  - no `npm`
  - no graph mutation
- `v0.2`
  - only if `v0.1` usage shows these are needed
  - improved stable layout
  - richer tooltips
  - better event reconstruction from iteration notes
  - branch-aware replay controls
  - optional action particles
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
- node color by kind or status
- edge color by relation type
- hover or click details
- embedded event stream
- history scroller or timeline control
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

## Core decision

`v0.1` should introduce a new implementation-local utility:

- `basin_visualize.py`

The utility should live under:

- `implementation/src/`

The specification should live under:

- `implementation/specifications/`

Any future install helper should live under:

- `implementation/scripts/`

The utility should be separate from `rc-basins-cli`.

Reason:

- `rc-basins-cli` mutates and validates basin structure
- `basin_visualize.py` reads basin structure and renders inspection artifacts
- keeping them separate avoids making visualization a structural authority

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

- `implementation/scripts/install-visualization-assets.sh`

The helper should:

- fetch a pinned D3 release, initially `d3@7.9.0`
- write only to the ignored local browser-asset cache
- verify the fetched asset with a recorded checksum before reporting success
- print the installed local path
- fail clearly when network access or checksum verification fails

The helper should not:

- run `npm`
- create `node_modules/`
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

- `python3 implementation/src/basin_visualize.py BASIN --recursive --output OUTPUT.html --d3-path implementation/vendor/d3/d3.v7.min.js`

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
- radius changes
- temporal ghosting through opacity
- focused pulse on the active event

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

## Implementation sequence

### Step 1. Add this specification

Create:

- `implementation/specifications/basin-visualization.md`

No executable visualization behavior is required at this step.

### Step 2. Add ignored local asset policy

Add an ignore rule for the local browser asset cache.

Candidate rule:

- `implementation/vendor/`

This prevents fetched D3 files from entering the repository.

### Step 3. Add install helper

Create:

- `implementation/scripts/install-visualization-assets.sh`

The helper should fetch and verify the pinned D3 file without using `npm`.

### Step 4. Add extractor and renderer

Create:

- `implementation/src/basin_visualize.py`

Minimum behavior:

- parse command arguments
- load one graph registry
- optionally recurse through descendant refinement registries
- namespace graph-local ids
- compute degree / citation centrality
- derive a deterministic event stream
- emit a local HTML file
- refuse missing D3 path unless a URL or self-contained mode is explicitly used
- render a history scroller and replay controls in the generated HTML
- animate node and edge appearance during replay

### Step 5. Add tests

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

### Step 6. Smoke render a live basin

Run the utility against one live basin family with nested refinements.

The smoke result should confirm:

- HTML is generated
- no absolute repository paths appear in generated HTML
- expected node and edge counts are visible in embedded data
- event count and ordering strategy are visible in embedded metadata
- missing D3 produces a clear failure
- installed D3 path produces a renderable local HTML file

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
