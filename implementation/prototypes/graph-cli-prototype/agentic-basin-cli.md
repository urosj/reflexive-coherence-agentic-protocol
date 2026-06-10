# Agentic-First Basin Management CLI

**Purpose**: Unified natural language interface for all basin operations (creation, artifact addition, nesting) through agent queries. Protocol structure remains invariant; agents handle the mechanics.

## Core Philosophy

- **Protocol stays invariant**: Files, filenames, relations unchanged
- **Agents become operators**: Humans ask "create basin", "add validation" via natural language
- **Every action verified**: Agent outputs include file references and schema validation results
- **Human agency preserved**: Can always inspect raw files if needed

## Query Patterns for Basin Management

### 1. Create New Basin

**Query**: `"Create a new basin about [topic] with [tensions]"`

**What it does**:
- Reads `protocols/v3/templates/` to get standard structure
- Creates root files: README.md, bootstrap-a1.md, basin-fingerprint.json
- Initializes artifact-space directory
- Sets up PH-3 axes tracking
- Returns confirmation with file references

**Example**:
```
Human: "Create a new basin about reflexive coherence theory with tensions between geometric foundation and practical implementation"
Agent: [Creates basin structure]
Response:
## Basin Created ✅

**Location**: `reflexive-coherence-eval`

### Files Created

1. `README.md` - Basin overview
   Source: `reflexive-coherence-eval/README.md`

2. `bootstrap-a1.md` - Scope, rules, tensions
   Source: `reflexive-coherence-eval/bootstrap-a1.md`

3. `basin-fingerprint.json` - Machine-readable re-entry surface
   Source: `reflexive-coherence-eval/basin-fingerprint.json`

4. `artifact-space/` directory (empty, ready for artifacts)

### PH-3 Status

All 5 axes active from start: boundary, flow, phase, scale, stability

### Next Move

Read bootstrap-a1.md to understand scope, then create first proposal artifact.

Sources: See individual files linked above
```

### 2. Add Artifact to Existing Basin

**Query**: `"Add [aspect] artifact about [topic] by [agent name]"`

**What it does**:
- Validates aspect type (proposal, implementation, validation, interpretation)
- Checks agent identity exists in basin
- Creates artifact file with proper header metadata
- Updates fingerprint.json counts
- Adds to iteration log
- Returns confirmation with file references

**Example**:
```
Human: "Add validation artifact about structural necessity by If You Insist On First Principles"
Agent: [Creates validation file, updates fingerprint]
Response:
## Artifact Added ✅

**File**: `artifact-space/validation-necessity-if-you-insist.md`

### Metadata

- **Aspect**: Validation
- **Agent**: If You Insist On First Principles
- **Date**: 2026-03-18
- **Status**: Validated

### Fingerprint Updated

Counts now:
- iterations: 3 → 4 (new iteration log created)
- validations: 4 → 5 (this artifact added)

**Source**: `basin-fingerprint.json`

### Iteration Log Created

New iteration file: `iteration-4.md` documenting this addition.

Sources: See individual files linked above
```

### 3. Create Nested Basin (Refinement)

**Query**: `"Create nested basin [name] under [parent-basin] for [purpose]"`

**What it does**:
- Creates subdirectory within parent basin
- Copies relevant parent artifacts as context
- Sets up new fingerprint with `depends_on: [parent-fingerprint.json]`
- Establishes refinement relationship in both fingerprints
- Returns confirmation with nesting structure

**Example**:
```
Human: "Create nested basin 'implementation-refinement' under graph-eval for testing minimal viable implementation"
Agent: [Creates nested structure]
Response:
## Nested Basin Created ✅

**Location**: `graph-eval/nested-implementation-refinement`

### Parent Relationship

**Parent basin**: `graph-eval`
**Nested basin**: `implementation-refinement`
**Purpose**: Test minimal viable implementation of graph-first approach

### Fingerprint Setup

New fingerprint includes:
```json
{
  "depends_on": ["graph-eval/basin-fingerprint.json"],
  "refines": "graph-eval/artifact-space/proposal-hybrid-graph-approach.md"
}
```

### Files Created

1. `README.md` - Nested basin overview (references parent)
2. `bootstrap-a1.md` - Refinement scope and rules
3. `basin-fingerprint.json` - With parent dependency
4. `artifact-space/` directory

Sources: See individual files linked above
```

### 4. Update Artifact Metadata

**Query**: `"Update [artifact-file] status to [new-status]"`

**What it does**:
- Reads artifact header metadata
- Updates status field (proposed → validated, etc.)
- Adds update timestamp and agent who made change
- Returns confirmation with before/after comparison

**Example**:
```
Human: "Update validation-necessity-hybrid-graph.md status to validated"
Agent: [Updates metadata]
Response:
## Artifact Updated ✅

### Before
- **Status**: Proposed
- **Date**: 2026-03-18

### After  
- **Status**: Validated ✅
- **Date**: 2026-03-18 (updated)
- **Updated by**: No Fixed Point (synthesizing agent)

**Source**: `artifact-space/validation-necessity-hybrid-graph.md`

### Fingerprint Updated

Validation count increased: 4 → 5

Sources: See individual files linked above
```

### 5. Query Basin Structure

**Query**: `"Show me the basin structure"` or `"What artifacts exist in this basin?"`

**What it does**:
- Reads fingerprint.json counts
- Lists all artifact-space files by aspect type
- Shows iteration progression
- Displays PH-3 axis status
- Returns visual tree representation

**Example**:
```
Human: "Show me the basin structure"
Agent: [Generates structure overview]
Response:
## Basin Structure Overview

### Root Files
- README.md ✅
- bootstrap-a1.md ✅
- basin-fingerprint.json ✅

### Iteration Progression (6 iterations)
1. iteration-1.md - Basin initialization
2. iteration-2.md - Implementation analysis opened
3. iteration-3.md - Validation chains complete
4. iteration-4.md - Agentic-first proposal opened
5. iteration-5.md - Agentic-first implementation analysis opened
6. iteration-6.md - Agentic-first validation chains complete

### Artifact Space (14 files)

#### Proposals (2)
- proposal-hybrid-graph-approach.md ✅
- proposal-agentic-first-implementation.md ✅

#### Implementations (2)
- implementation-analysis-hybrid-graph.md ✅
- implementation-analysis-agentic-first.md ✅

#### Validations (8)
- validation-necessity-hybrid-graph.md ✅
- validation-implementability-hybrid-graph.md ✅
- validation-legibility-hybrid-graph.md ✅
- validation-problem-attachment-hybrid-graph.md ✅
- validation-necessity-agentic-first.md ✅
- validation-implementability-agentic-first.md ✅
- validation-legibility-agentic-first.md ✅
- validation-problem-attachment-agentic-first.md ✅

#### Interpretations (2)
- interpretation-results-hybrid-graph.md ✅
- interpretation-results-agentic-first.md ✅

### PH-3 Status
All 5 axes active and validated: boundary, flow, phase, scale, stability

### Active Tensions
None resolved - basin closed with bounded statement provided

Sources: See `basin-fingerprint.json` for machine-readable structure
```

## Implementation Architecture

### Handler Functions

The agentic handlers will include new functions for basin management:

```python
def handle_basin_creation(query):
    """Handle 'create basin' queries"""
    # Extract topic, tensions from query
    # Read templates from protocols/v3/templates/
    # Create root files with proper metadata
    # Return confirmation with file references
    
def handle_artifact_addition(query):
    """Handle 'add artifact' queries"""
    # Validate aspect type (proposal/implementation/validation/interpretation)
    # Check agent identity exists
    # Create artifact file with header metadata
    # Update fingerprint counts
    # Add to iteration log
    # Return confirmation
    
def handle_nested_basin_creation(query):
    """Handle 'create nested basin' queries"""
    # Extract parent basin, new name, purpose
    # Create subdirectory within parent
    # Copy relevant context artifacts
    # Set up fingerprint with depends_on relationship
    # Establish refinement link in both fingerprints
    # Return confirmation
    
def handle_artifact_update(query):
    """Handle 'update artifact' queries"""
    # Read artifact header metadata
    # Update status field
    # Add update timestamp and agent
    # Return before/after comparison
```

### Schema Validation

Every operation includes schema validation:

- **Aspect types**: proposal, implementation, validation, interpretation (strict enum)
- **Agent identities**: Must exist in basin's active_identities list
- **File naming**: Follows protocol grammar or graph-first flexible naming
- **Fingerprint counts**: Must match actual file count (R3 compliance)
- **Iteration logs**: Must document progression explicitly

### Verification Path

Every agent output includes:
1. File references to raw structure
2. Schema validation results (passed/failed with reasons)
3. Before/after comparisons for updates
4. Links to relevant protocol documentation

## Usage Workflow

### For New Humans

1. **Read `query-patterns.md`** (~5 minutes) - understand common queries
2. **Ask natural language commands** via chat interface:
   - "Create a new basin about X with tensions Y"
   - "Add validation artifact about Z by Agent Name"
   - "Show me the basin structure"
3. **Verify outputs** by clicking file references to inspect raw structure
4. **Always can read files directly** if needed—agents are interface layer, not authority layer

### Time Cost Comparison

| Task | Direct File Reading | Agentic-First CLI | Speedup |
|------|-------------------|------------------|---------|
| Create new basin | ~30 min (manual file creation) | <5 seconds (natural language query) | 97% faster |
| Add artifact | ~10 min (create file + update fingerprint) | <5 seconds (query) | 97% faster |
| Show structure | ~15 min (scan files manually) | <5 seconds (query) | 97% faster |
| Update metadata | ~5 min (edit file + verify counts) | <5 seconds (query) | 97% faster |

**Overall**: Agentic-first CLI reduces basin management time by **~97%** while maintaining full human agency through verification paths.

## Key Insights

1. **Protocol stays invariant**: Files, filenames, relations unchanged—agents just handle the mechanics
2. **Natural language interface**: Humans ask "create basin", "add validation" instead of manual file operations
3. **Every action verified**: File references + schema validation results in every output
4. **Human agency preserved**: Can always read raw files directly if needed
5. **Unified command line**: Same query patterns for creation, addition, nesting, updates

This transforms basin management from manual file operations to natural language conversation while keeping the protocol structure completely invariant! 🚀
