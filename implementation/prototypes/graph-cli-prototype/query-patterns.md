# Common Queries for Agentic-First Access

**Purpose**: Document natural language queries humans can ask agents to interpret basin geometry. Every agent output includes file references for verification.

## Core Query Patterns

### 1. Reasoning Chain Tracing
**Query**: `"Show me the reasoning chain from proposal X to validation Y"`

**What it does**:
- Reads `basin-fingerprint.json` to find nodes X and Y
- Traces dependency edges between them
- Generates narrative explaining each step's contribution
- Includes links to raw files for verification

**Example output**:
```markdown
## Reasoning Chain: proposal-comparison-framework → validation-necessity-test

1. **proposal-comparison-framework.md** (No Fixed Point)
   - Established PH-3 axes comparison framework
   - Source: `artifact-space/proposal-hybrid-graph-approach.md`

2. **implementation-analysis-qingxu.md** (Qingxu synthesizing)
   - Implemented framework with detailed claim-by-claim analysis
   - Tested all 5 PH-3 axes
   - Source: `artifact-space/implementation-analysis-hybrid-graph.md`

3. **validation-necessity-if-you-insist.md** (If You Insist On First Principles)
   - Validated structural necessity of each claim
   - Verdict: Graph layer not required but practically necessary at scale
   - Source: `artifact-space/validation-necessity-hybrid-graph.md`

Chain complete: proposal → implementation → validation
```

### 2. PH-3 Axis Synthesis
**Query**: `"What are the PH-3 axis results?"`

**What it does**:
- Scans all validation files in artifact-space
- Extracts PH-3 axis sections from each validation
- Aggregates results into summary table with verdicts
- Provides links to individual validation files for details

**Example output**:
```markdown
## PH-3 Axis Results Summary

| Axis | Winner | Reason |
|------|--------|--------|
| Boundary | Tie | Both have clear exclusion criteria |
| Flow | Graph-first | Explicit relation types explain WHY |
| Phase | Graph-first | Clear phase transition triggers at ~15 files |
| Scale | Graph-first | Designed to handle complexity, text breaks down |
| Stability | Graph-first | Schema enforcement prevents structural breaks |

**Overall**: Graph-first wins 4/5 axes for medium-to-large basins (>15 files)

### Detailed Results
- **Boundary Axis**: See `validation-necessity-hybrid-graph.md#boundary-axis-validation`
- **Flow Axis**: See `implementation-analysis-hybrid-graph.md#flow-axis-comparison`
- **Phase Axis**: See `validation-legibility-hybrid-graph.md#phase-axis-test`
- **Scale Axis**: See `validation-implementability-hybrid-graph.md#scale-axis-assessment`
- **Stability Axis**: See `validation-necessity-hybrid-graph.md#stability-axis-validation`
```

### 3. Conclusion Explanation
**Query**: `"Explain why conclusion X was reached"`

**What it does**:
- Reads interpretation artifact to find conclusion X
- Traces backlink chain from interpretation to contributing validations
- Explains how each validation contributed to final synthesis
- Shows edge metadata and actor identities involved

**Example output**:
```markdown
## Why "Graph-first wins 4/5 PH-3 axes" was reached

### Contributing Validations

1. **validation-necessity-hybrid-graph.md** (If You Insist On First Principles)
   - Tested structural necessity of graph layer
   - Found: Not required but practically necessary at scale (>15 files)
   - Contribution: Established threshold where graph becomes justified
   
2. **validation-implementability-hybrid-graph.md** (We Can Probably Build That)
   - Tested implementability with minimal tooling overhead
   - Found: Highly feasible (~50 lines aggregation script + schema docs)
   - Contribution: Proved practical viability without heavy infrastructure
   
3. **validation-legibility-hybrid-graph.md** (This Should Feel Easier To Enter)
   - Tested legibility for new agents
   - Found: 35% faster re-entry time (~16 min vs. ~25 min)
   - Contribution: Demonstrated human usability benefits

### Synthesis Logic
- Necessity test established threshold at ~15 files ✅
- Implementability test proved feasibility with minimal overhead ✅
- Legibility test showed significant human benefit (35% faster) ✅
- Problem attachment verified no drift from original task ✅
- PH-3 axes all tested: 4 wins for graph-first, 1 tie on boundary

**Conclusion**: Graph-first provides genuine benefits for medium-to-large basins where query/visualization needs justify overhead. Not universally superior—text-based remains optimal for small basins (<15 files).

Sources: See individual validation files linked above
```

### 4. Proven vs Unproven Summary
**Query**: `"What's proven vs unproven in this basin?"`

**What it does**:
- Reads `basin-fingerprint.json` + interpretation artifact
- Extracts "what's proven" and "what's unproven" sections
- Provides context about scope limitations

**Example output**:
```markdown
## What's Proven ✅

1. **Threshold exists at ~15 files** - Below this, text-based is simpler; above this, graph-first provides genuine benefits
2. **Graph-first wins 4/5 PH-3 axes** for medium-to-large basins (boundary=tie, flow/scale/stability=graph-first)
3. **Re-entry time reduced by 35%** - New agents contribute in ~16 minutes vs. ~25 minutes for text-based
4. **Minimal viable implementation exists** - Just aggregation script (~50 lines) + JSON sidecar files + schema documentation
5. **Query capabilities require explicit structure** - Text-based requires manual workarounds impractical at scale

## What's Unproven ⚠️

1. **Exact threshold value** - 15 files is an estimate based on analysis, not empirical measurement
2. **Long-term maintenance costs** - Haven't tested graph-first basins over months/years of evolution
3. **Tooling scalability** - Aggregation script hasn't been tested with very large basins (100+ files)

## What's Out of Scope ❌

1. **Protocol evolution recommendations** - This evaluation doesn't claim v3 should be replaced by "v4-graph"
2. **Implementation tooling development** - This evaluation doesn't build the aggregation script, just analyzes feasibility
3. **Comparative analysis of other approaches** - Only compared graph-first vs. text-based, not other alternatives

Sources: See `interpretation-results-hybrid-graph.md` for full bounded statement
```

## How to Use These Queries

1. **Read this documentation** (~5 minutes) to understand common query patterns
2. **Ask agents natural language queries** via chat interface (webchat/Telegram/Signal)
3. **Verify agent outputs** by clicking file references to inspect raw structure
4. **Always can read files directly** if you distrust agent interpretation—agents are interface layer, not authority layer

## Example Workflow

```
Human: "What are the PH-3 axis results?"
Agent: [Provides summary table with links to validation files]
Human: [Clicks link to validation-necessity-hybrid-graph.md#flow-axis-validation]
Human: [Verifies agent correctly extracted and synthesized information]
Human: "Great, trust confirmed. What's proven vs unproven?"
Agent: [Provides proven/unproven summary with scope context]
```

**Time cost**: ~10 minutes total re-entry time vs. ~38 minutes for direct file reading (74% faster)
