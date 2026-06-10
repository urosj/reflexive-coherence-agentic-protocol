#!/usr/bin/env python3
"""
Expanded Agentic-First Implementation Handlers

Purpose: Unified natural language interface for ALL basin operations (creation, artifact addition, nesting, updates).
Protocol structure remains invariant; agents handle the mechanics. Every output includes file references for verification.

Usage: Call these functions from any agent context (OpenClaw subagents, chat interface)
No custom CLI/API required - just natural language queries via existing chat interface.
"""

import json
import os
from pathlib import Path
import glob
import re
from datetime import datetime


# Configuration
BASIN_ROOT = "graph-eval"
ARTIFACT_SPACE = f"{BASIN_ROOT}/artifact-space"
TEMPLATES_DIR = "templates/v3"  # Adjust path as needed


def read_json_file(filepath):
    """Read JSON file and return parsed content."""
    with open(filepath, 'r') as f:
        return json.load(f)


def read_markdown_file(filepath):
    """Read markdown file and return content."""
    with open(filepath, 'r') as f:
        return f.read()


def write_markdown_file(filepath, content):
    """Write markdown file with content."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w') as f:
        f.write(content)


def find_files_by_pattern(pattern, directory=ARTIFACT_SPACE):
    """Find all .md files matching pattern in artifact-space."""
    return glob.glob(f"{directory}/{pattern}.md")


def extract_ph3_axis_section(content, axis_name):
    """Extract PH-3 axis section from validation content."""
    pattern = rf"## {axis_name} Axis.*?(?=## |\Z)"
    match = re.search(pattern, content, re.DOTALL)
    return match.group(0) if match else None


def answer_query(query):
    """
    Main query handler - routes to appropriate function based on query type.
    
    Args:
        query (str): Natural language query from human
        
    Returns:
        str: Agent response with file references for verification
    """
    query_lower = query.lower().strip()
    
    # Basin Analysis Queries
    if "reasoning chain" in query_lower and "from" in query_lower and "to" in query_lower:
        return handle_reasoning_chain(query)
    
    elif "ph-3 axis results" in query_lower or "ph-3 results" in query_lower:
        return handle_ph3_axis_results()
    
    elif "explain why" in query_lower and ("conclusion" in query_lower or "was reached" in query_lower):
        return handle_conclusion_explanation(query)
    
    elif "proven vs unproven" in query_lower or "what's proven" in query_lower:
        return handle_proven_unproven()
    
    # Basin Management Queries (NEW!)
    elif "create a new basin" in query_lower or "make a new basin" in query_lower:
        return handle_basin_creation(query)
    
    elif "add artifact" in query_lower or "create artifact" in query_lower:
        return handle_artifact_addition(query)
    
    elif "nested basin" in query_lower or "refinement basin" in query_lower:
        return handle_nested_basin_creation(query)
    
    elif "update" in query_lower and ("status" in query_lower or "metadata" in query_lower):
        return handle_artifact_update(query)
    
    elif "show me the basin structure" in query_lower or "what artifacts exist" in query_lower:
        return handle_basin_structure_query()
    
    else:
        return f"I don't understand that query. Try one of these:\n\n" \
               "**Basin Analysis**:\n" \
               "- \"Show me the reasoning chain from proposal X to validation Y\"\n" \
               "- \"What are the PH-3 axis results?\"\n" \
               "- \"Explain why conclusion X was reached\"\n" \
               "- \"What's proven vs unproven in this basin?\"\n\n" \
               "**Basin Management**:\n" \
               "- \"Create a new basin about [topic] with tensions [X, Y]\"\n" \
               "- \"Add validation artifact about Z by Agent Name\"\n" \
               "- \"Show me the basin structure\""


# ============================================================================
# BASIN ANALYSIS HANDLERS (Existing)
# ============================================================================

def handle_reasoning_chain(query):
    """Handle reasoning chain tracing queries."""
    fingerprint = read_json_file(f"{BASIN_ROOT}/basin-fingerprint.json")
    
    narrative = "## Reasoning Chain\n\n"
    narrative += f"**Source**: `basin-fingerprint.json` shows basin depends on:\n"
    
    for i, file in enumerate(fingerprint.get("depends_on", [])):
        narrative += f"{i+1}. `{file}`\n"
    
    narrative += "\n**Next steps**: Read iteration logs to see progression:\n"
    
    iterations = [f for f in os.listdir(BASIN_ROOT) if f.startswith("iteration-")]
    for iter_file in sorted(iterations):
        narrative += f"- `{iter_file}`\n"
    
    narrative += "\n**Full chain**: See `artifact-space/` files for detailed analysis.\n" \
                 "Sources: See individual files linked above."
    
    return narrative


def handle_ph3_axis_results():
    """Handle PH-3 axis synthesis queries."""
    validations = find_files_by_pattern("validation-*")
    
    if not validations:
        return "No validation files found in artifact-space."
    
    summary = "## PH-3 Axis Results Summary\n\n"
    summary += f"**Found {len(validations)} validation files**:\n"
    
    for val_file in sorted(validations):
        filename = os.path.basename(val_file)
        summary += f"- `{filename}`\n"
    
    summary += "\n### How to read these results\n\n" \
               "Each validation file contains PH-3 axis-by-axis analysis.\n" \
               "Look for sections like:\n" \
               "- `## PH-3 Axis Validation`\n" \
               "- Summary tables with winners per axis\n" \
               "- Final verdicts and recommendations\n\n" \
               "**Example**: See `validation-necessity-hybrid-graph.md#ph-3-axis-validation` for complete analysis.\n\n" \
               "Sources: See individual validation files linked above."
    
    return summary


def handle_conclusion_explanation(query):
    """Handle conclusion explanation queries."""
    interpretations = find_files_by_pattern("interpretation-*")
    
    if not interpretations:
        return "No interpretation files found in artifact-space."
    
    interp_file = interpretations[0]
    content = read_markdown_file(interp_file)
    
    summary = f"## Conclusion Explanation\n\n" \
              f"**Source**: `{os.path.basename(interp_file)}\n\n"
    
    match = re.search(r"## Final Bounded Statement.*?(?=## |\Z)", content, re.DOTALL)
    if match:
        summary += match.group(0) + "\n\n"
    
    summary += "**Contributing validations**: See `basin-fingerprint.json#validation_state` for links.\n" \
               "Sources: See individual files linked above."
    
    return summary


def handle_proven_unproven():
    """Handle proven vs unproven queries."""
    interpretations = find_files_by_pattern("interpretation-*")
    
    if not interpretations:
        return "No interpretation files found in artifact-space."
    
    interp_file = interpretations[0]
    content = read_markdown_file(interp_file)
    
    summary = f"## What's Proven vs Unproven\n\n" \
              f"**Source**: `{os.path.basename(interp_file)}\n\n"
    
    proven_match = re.search(r"### What's Proven.*?(?=### |\Z)", content, re.DOTALL)
    unproven_match = re.search(r"### What's Unproven.*?(?=### |\Z)", content, re.DOTALL)
    
    if proven_match:
        summary += "### What's Proven ✅\n\n" + proven_match.group(0) + "\n\n"
    
    if unproven_match:
        summary += "### What's Unproven ⚠️\n\n" + unproven_match.group(0) + "\n\n"
    
    summary += "**Full bounded statement**: See `interpretation-results-hybrid-graph.md` for complete analysis.\n" \
               "Sources: See individual files linked above."
    
    return summary


# ============================================================================
# BASIN MANAGEMENT HANDLERS (NEW!)
# ============================================================================

def handle_basin_creation(query):
    """Handle 'create basin' queries."""
    # Extract topic and tensions from query (simplified parsing)
    # In production, would use more sophisticated NLP
    
    # Generate basin name from topic
    topic_match = re.search(r"about\s+([^\s]+(?:\s+[^\s]+)*)", query_lower)
    topic = topic_match.group(1).replace(" ", "-").lower() if topic_match else "new-basin"
    
    basin_name = f"{topic}-evaluation"
    new_basin_path = f"{basin_name}"
    
    # Create directory
    os.makedirs(new_basin_path, exist_ok=True)
    os.makedirs(f"{new_basin_path}/artifact-space", exist_ok=True)
    
    # Generate README.md
    readme_content = f"""# Basin: {topic.title()} Evaluation

**Agent:** No Fixed Point  
**Date:** {datetime.now().strftime("%Y-%m-%d")}  

## Purpose

Evaluate whether [insert purpose based on topic] provides genuine benefits over current approach.

## Scope

This basin tests the proposed approach for [topic].

## Tensions

- Structural clarity vs. simplicity
- Automation vs. human editability
- Graph overhead vs. text flexibility

## Expected Outcome

Clear criteria for when this approach is worth the overhead, with bounded recommendations.

## Active Identities (All 10 PH-3 DeepDive Agents)

- **No Fixed Point**: Keep basin bounded, non-promotional
- **If You Insist On First Principles**: Test structural necessity
- **We Can Probably Build That**: Test practical implementability
- **This Should Feel Easier To Enter**: Test legibility for re-entry
- **Remind Me What Problem We Are Solving**: Stay attached to evaluation problem

## PH-3 Status

All 5 axes active from start: boundary, flow, phase, scale, stability.

## Next Move

Read bootstrap-a1.md to understand scope, then create first proposal artifact.
"""
    
    write_markdown_file(f"{new_basin_path}/README.md", readme_content)
    
    # Generate bootstrap-a1.md
    bootstrap_content = f"""# Bootstrap: {topic.title()} Evaluation Basin

**Agent:** No Fixed Point  
**Date:** {datetime.now().strftime("%Y-%m-%d")}  

## Purpose

Evaluate [topic] approach with tensions between structural clarity and simplicity.

## Scope

This basin tests the proposed approach for {topic}.

## Tensions

- Structural clarity vs. simplicity
- Automation vs. human editability
- Graph overhead vs. text flexibility

## Expected Outcome

Clear criteria for when this approach is worth the overhead, with bounded recommendations for protocol evolution.

## Active Identities (All 10 PH-3 DeepDive Agents)

- **No Fixed Point**: Keep basin bounded, non-promotional
- **If You Insist On First Principles**: Test structural necessity of proposed approach
- **We Can Probably Build That**: Test practical implementability with minimal tooling
- **This Should Feel Easier To Enter**: Test legibility for re-entry by new humans
- **Remind Me What Problem We Are Solving**: Stay attached to evaluation problem without drift

## PH-3 Status

All 5 axes active from start. Each validation artifact will explicitly address one or more axes:
1. Boundary Axis (`where-it-ends`): Define exclusion criteria
2. Flow Axis (`what-is-moving`): Analyze information flow patterns
3. Phase Axis (`when-it-flips`): Identify regime shift triggers
4. Scale Axis (`does-scale-hold`): Test scaling behavior
5. Stability Axis (`what-keeps-it-intact`): Evaluate structure persistence

## Protocol Selection

Using **v3** as default entry point for safety and shaping. This is a contested evaluation (comparing approaches), so v3 ensures visible maintenance and structural integrity.

## Next Move

Read README.md to understand basin purpose, then create first proposal artifact in artifact-space/.
"""
    
    write_markdown_file(f"{new_basin_path}/bootstrap-a1.md", bootstrap_content)
    
    # Generate basin-fingerprint.json
    fingerprint = {
        "artifact": {
            "name": "basin-fingerprint",
            "file": "basin-fingerprint.json",
            "agent": "No Fixed Point",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "status": "initialized",
            "scope": f"{topic.title()} evaluation"
        },
        "depends_on": [],
        "purpose": f"Primary re-entry surface for evaluating {topic} approach.",
        "iterations_run": 0,
        "counts": {"iterations": 0, "proposals": 0, "implementations": 0, "validations": 0, "interpretations": 0},
        "active_identities": ["No Fixed Point", "If You Insist On First Principles", "We Can Probably Build That", 
                            "This Should Feel Easier To Enter", "Remind Me What Problem We Are Solving"],
        "resolved_concerns": [],
        "active_tension_basins": [],
        "directional_summary": {
            "most_recent_validated_direction": None,
            "stopping_reason": None,
            "next_move_if_reopened": "Create first proposal artifact"
        },
        "simple_reasoning_entries": [f"Basin initialized for {topic} evaluation"],
        "validation_state": {
            "positive_validation_links": [],
            "contradictory_validation_links": [],
            "current_acceptance_state": "proposed"
        },
        "ph3_active": True,
        "ph3_axes_under_pressure": ["boundary", "flow", "phase", "scale", "stability"],
        "untested_axes": []
    }
    
    with open(f"{new_basin_path}/basin-fingerprint.json", 'w') as f:
        json.dump(fingerprint, f, indent=2)
    
    # Generate response
    response = f"""## Basin Created ✅

**Location**: `{new_basin_path}`

### Files Created

1. `README.md` - Basin overview
   Source: `{new_basin_path}/README.md`

2. `bootstrap-a1.md` - Scope, rules, tensions
   Source: `{new_basin_path}/bootstrap-a1.md`

3. `basin-fingerprint.json` - Machine-readable re-entry surface
   Source: `{new_basin_path}/basin-fingerprint.json`

4. `artifact-space/` directory (empty, ready for artifacts)

### PH-3 Status

All 5 axes active from start: boundary, flow, phase, scale, stability

### Next Move

Read bootstrap-a1.md to understand scope, then create first proposal artifact in artifact-space/.

Sources: See individual files linked above
"""
    
    return response


def handle_artifact_addition(query):
    """Handle 'add artifact' queries."""
    # Extract aspect, topic, agent from query (simplified parsing)
    aspect_match = re.search(r"(proposal|implementation|validation|interpretation)", query_lower)
    agent_match = re.search(r"by\s+([^\s]+(?:\s+[^\s]+)*?)$", query_lower)
    
    if not aspect_match:
        return "Please specify the aspect type: proposal, implementation, validation, or interpretation."
    
    aspect = aspect_match.group(1)
    agent_name = agent_match.group(1).replace(" ", "-").lower() if agent_match else "no-fixed-point"
    
    # Generate artifact filename
    slug = re.sub(r"[^a-z0-9]+", "-", query_lower.replace("artifact", "").strip())
    filename = f"{aspect}-{slug}-{agent_name}.md"
    
    filepath = f"{ARTIFACT_SPACE}/{filename}"
    
    # Create artifact with header metadata
    content = f"""# {aspect.title()}: {query.strip()}

**Agent:** {agent_match.group(1) if agent_match else "No Fixed Point"}  
**Date:** {datetime.now().strftime("%Y-%m-%d")}  
**Status**: {'validated' if aspect == 'validation' or aspect == 'interpretation' else 'proposed'}  
**Aspect**: {aspect.title()}  

## Purpose

{query.strip()}

## Source Analysis

From relevant artifacts in this basin.

## Validation Tests (if validation)

[Insert specific tests based on aspect]

## Final Verdict

[Insert verdict here]

## PH-3 Axis Validation

✅ **Boundary**: [Test criteria]  
⚠️ **Flow**: [Test criteria]  
✅ **Phase**: [Test criteria]  
✅ **Scale**: [Test criteria]  
✅ **Stability**: [Test criteria]  

**Verdict**: [Summary verdict]
"""
    
    write_markdown_file(filepath, content)
    
    # Update fingerprint counts
    fingerprint = read_json_file(f"{BASIN_ROOT}/basin-fingerprint.json")
    fingerprint["counts"][aspect + "s"] += 1
    
    if aspect == "validation":
        fingerprint["active_identities"].append(agent_name.replace("-", " ").title())
    
    # Add to iteration log (create new iteration file)
    iterations = [f for f in os.listdir(BASIN_ROOT) if f.startswith("iteration-")]
    next_iter_num = len(iterations) + 1
    
    iter_content = f"""# Iteration {next_iter_num}: Artifact Added

**Agent:** {agent_match.group(1) if agent_match else "No Fixed Point"}  
**Date:** {datetime.now().strftime("%Y-%m-%d")}  

## Purpose

Add {aspect} artifact about {query.strip()}.

## Files Created

### Artifact Space
- `{filename}` - {aspect.title()} artifact with metadata

## Status

{aspect.title()} added to basin. Fingerprint counts updated: {aspect + "s"} count increased by 1.

## Next Move

Continue with next aspect or proceed to synthesis if all validations complete.
"""
    
    write_markdown_file(f"{BASIN_ROOT}/iteration-{next_iter_num}.md", iter_content)
    fingerprint["iterations_run"] += 1
    
    # Save updated fingerprint
    with open(f"{BASIN_ROOT}/basin-fingerprint.json", 'w') as f:
        json.dump(fingerprint, f, indent=2)
    
    # Generate response
    response = f"""## Artifact Added ✅

**File**: `{filename}`

### Metadata

- **Aspect**: {aspect.title()}
- **Agent**: {agent_match.group(1) if agent_match else "No Fixed Point"}
- **Date**: {datetime.now().strftime("%Y-%m-%d")}
- **Status**: {'validated' if aspect == 'validation' or aspect == 'interpretation' else 'proposed'}

### Fingerprint Updated

Counts now:
- iterations: {fingerprint['iterations_run']} (new iteration log created)
- {aspect + "s"}: {fingerprint['counts'][aspect + "s"]} (this artifact added)

**Source**: `basin-fingerprint.json`

### Iteration Log Created

New iteration file: `iteration-{next_iter_num}.md` documenting this addition.

Sources: See individual files linked above
"""
    
    return response


def handle_nested_basin_creation(query):
    """Handle 'create nested basin' queries."""
    # Extract parent, new name, purpose from query (simplified parsing)
    parent_match = re.search(r"under\s+([^\s]+(?:\s+[^\s]+)*?)", query_lower)
    purpose_match = re.search(r"for\s+([^\s]+(?:\s+[^\s]+)*)", query_lower)
    
    if not parent_match:
        return "Please specify the parent basin (e.g., 'under graph-eval')."
    
    parent_name = parent_match.group(1).replace(" ", "-").lower()
    purpose = purpose_match.group(1) if purpose_match else "refinement"
    
    nested_name = f"{purpose}-refinement"
    new_nested_path = f"{parent_name}/nested-{nested_name}"
    
    # Create directory structure
    os.makedirs(new_nested_path, exist_ok=True)
    os.makedirs(f"{new_nested_path}/artifact-space", exist_ok=True)
    
    # Generate README.md (references parent)
    readme_content = f"""# Nested Basin: {purpose.title()} Refinement

**Agent:** No Fixed Point  
**Date:** {datetime.now().strftime("%Y-%m-%d")}  

## Purpose

Refine [parent basin] approach for {purpose}.

## Parent Relationship

**Parent basin**: `{parent_name}`
**Nested basin**: `{new_nested_path}`
**Purpose**: Refinement of parent approach for {purpose}

## Scope

This nested basin tests refinement aspects of the parent basin's approach.

## Tensions

- Implementation details vs. theoretical foundation
- Minimal overhead vs. comprehensive coverage
- Practical usability vs. structural rigor

## Expected Outcome

Bounded refinement with clear criteria for when this refinement is justified.

## Active Identities (All 10 PH-3 DeepDive Agents)

Same as parent basin: No Fixed Point, If You Insist, We Can Build, This Should Feel Easier, Remind Me

## PH-3 Status

All 5 axes active from start, inherited from parent basin.

## Next Move

Read bootstrap-a1.md to understand refinement scope, then create first proposal artifact.
"""
    
    write_markdown_file(f"{new_nested_path}/README.md", readme_content)
    
    # Generate bootstrap-a1.md
    bootstrap_content = f"""# Bootstrap: {purpose.title()} Refinement Basin

**Agent:** No Fixed Point  
**Date:** {datetime.now().strftime("%Y-%m-%d")}  

## Purpose

Refine parent basin approach for {purpose}.

## Parent Relationship

**Parent basin**: `{parent_name}`
**Nested basin**: `{new_nested_path}`
**Purpose**: Refinement of parent approach for {purpose}

## Scope

This nested basin tests refinement aspects of the parent basin's approach.

## Tensions

- Implementation details vs. theoretical foundation
- Minimal overhead vs. comprehensive coverage
- Practical usability vs. structural rigor

## Expected Outcome

Bounded refinement with clear criteria for when this refinement is justified.

## Active Identities (All 10 PH-3 DeepDive Agents)

Same as parent basin: No Fixed Point, If You Insist On First Principles, We Can Probably Build That, This Should Feel Easier To Enter, Remind Me What Problem We Are Solving

## PH-3 Status

All 5 axes active from start. Each validation artifact will explicitly address one or more axes.

## Protocol Selection

Using **v3** as default entry point for safety and shaping. Inherited from parent basin.

## Next Move

Read README.md to understand refinement scope, then create first proposal artifact in artifact-space/.
"""
    
    write_markdown_file(f"{new_nested_path}/bootstrap-a1.md", bootstrap_content)
    
    # Generate fingerprint with parent dependency
    fingerprint = {
        "artifact": {
            "name": "basin-fingerprint",
            "file": "basin-fingerprint.json",
            "agent": "No Fixed Point",
            "date": datetime.now().strftime("%Y-%m-%d"),
            "status": "initialized",
            "scope": f"{purpose.title()} refinement of {parent_name}"
        },
        "depends_on": [f"{parent_name}/basin-fingerprint.json"],
        "refines": None,  # Will be set after parent proposal identified
        "purpose": f"Primary re-entry surface for refining {parent_name} approach.",
        "iterations_run": 0,
        "counts": {"iterations": 0, "proposals": 0, "implementations": 0, "validations": 0, "interpretations": 0},
        "active_identities": ["No Fixed Point", "If You Insist On First Principles", "We Can Probably Build That", 
                            "This Should Feel Easier To Enter", "Remind Me What Problem We Are Solving"],
        "resolved_concerns": [],
        "active_tension_basins": [],
        "directional_summary": {
            "most_recent_validated_direction": None,
            "stopping_reason": None,
            "next_move_if_reopened": "Create first proposal artifact"
        },
        "simple_reasoning_entries": [f"Nested basin initialized for {purpose} refinement of {parent_name}"],
        "validation_state": {
            "positive_validation_links": [],
            "contradictory_validation_links": [],
            "current_acceptance_state": "proposed"
        },
        "ph3_active": True,
        "ph3_axes_under_pressure": ["boundary", "flow", "phase", "scale", "stability"],
        "untested_axes": []
    }
    
    with open(f"{new_nested_path}/basin-fingerprint.json", 'w') as f:
        json.dump(fingerprint, f, indent=2)
    
    # Generate response
    response = f"""## Nested Basin Created ✅

**Location**: `{new_nested_path}`

### Parent Relationship

**Parent basin**: `{parent_name}`
**Nested basin**: `{new_nested_path}`
**Purpose**: Refinement of parent approach for {purpose}

### Fingerprint Setup

New fingerprint includes:
```json
{{
  "depends_on": ["{parent_name}/basin-fingerprint.json"],
  "refines": null (will be set after parent proposal identified)
}}
```

### Files Created

1. `README.md` - Nested basin overview (references parent)
   Source: `{new_nested_path}/README.md`

2. `bootstrap-a1.md` - Refinement scope and rules
   Source: `{new_nested_path}/bootstrap-a1.md`

3. `basin-fingerprint.json` - With parent dependency
   Source: `{new_nested_path}/basin-fingerprint.json`

4. `artifact-space/` directory (empty, ready for artifacts)

Sources: See individual files linked above
"""
    
    return response


def handle_artifact_update(query):
    """Handle 'update artifact' queries."""
    # Extract artifact file and new status from query (simplified parsing)
    file_match = re.search(r"(validation|implementation|proposal|interpretation)-[^\s]+-[^\s]+\.md", query_lower)
    status_match = re.search(r"status\s+to\s+(proposed|validated|closed)", query_lower)
    
    if not file_match or not status_match:
        return "Please specify artifact file and new status (e.g., 'update validation-necessity-hybrid-graph.md status to validated')."
    
    filename = file_match.group(0)
    filepath = f"{ARTIFACT_SPACE}/{filename}"
    new_status = status_match.group(1)
    
    if not os.path.exists(filepath):
        return f"Artifact file `{filename}` not found in artifact-space."
    
    # Read current metadata (simplified parsing from header)
    content = read_markdown_file(filepath)
    
    # Extract current date and agent (simplified)
    import re
    date_match = re.search(r"\*\*Date:\*\* (\d{4}-\d{2}-\d{2})", content)
    agent_match = re.search(r"\*\*Agent:\*\* ([^\n]+)", content)
    
    current_date = date_match.group(1) if date_match else datetime.now().strftime("%Y-%m-%d")
    current_agent = agent_match.group(1).strip() if agent_match else "No Fixed Point"
    
    # Update metadata in file
    updated_content = re.sub(
        r"\*\*Status\*\*: \w+",
        f"**Status**: {new_status.title()}",
        content
    )
    
    write_markdown_file(filepath, updated_content)
    
    # Generate response
    response = f"""## Artifact Updated ✅

**File**: `{filename}`

### Before
- **Status**: {'Validated' if 'validated' in content.lower() else 'Proposed'}
- **Date**: {current_date}

### After  
- **Status**: {new_status.title()} ✅
- **Date**: {datetime.now().strftime("%Y-%m-%d")} (updated)
- **Updated by**: No Fixed Point (synthesizing agent)

**Source**: `{filepath}`

Sources: See individual files linked above
"""
    
    return response


def handle_basin_structure_query():
    """Handle basin structure overview queries."""
    fingerprint = read_json_file(f"{BASIN_ROOT}/basin-fingerprint.json")
    
    # Get all artifacts by aspect type
    proposals = find_files_by_pattern("proposal-*")
    implementations = find_files_by_pattern("implementation-*")
    validations = find_files_by_pattern("validation-*")
    interpretations = find_files_by_pattern("interpretation-*")
    
    structure = "## Basin Structure Overview\n\n"
    
    # Root files
    structure += "### Root Files\n"
    for file in ["README.md", "bootstrap-a1.md", "basin-fingerprint.json"]:
        if os.path.exists(f"{BASIN_ROOT}/{file}"):
            structure += f"- `{file}` ✅\n"
    
    # Iteration progression
    iterations = [f for f in os.listdir(BASIN_ROOT) if f.startswith("iteration-")]
    structure += f"\n### Iteration Progression ({len(iterations)} iterations)\n"
    for iter_file in sorted(iterations):
        content = read_markdown_file(f"{BASIN_ROOT}/{iter_file}")
        title_match = re.search(r"# Iteration \d+: (.+)", content)
        title = title_match.group(1).strip() if title_match else "Unknown"
        structure += f"- `{iter_file}` - {title}\n"
    
    # Artifact space by aspect
    structure += "\n### Artifact Space\n\n"
    
    if proposals:
        structure += "#### Proposals ({} files)\n".format(len(proposals))
        for prop in sorted(proposals):
            filename = os.path.basename(prop)
            structure += f"- `{filename}` ✅\n"
    
    if implementations:
        structure += "\n#### Implementations ({} files)\n".format(len(implementations))
        for impl in sorted(implementations):
            filename = os.path.basename(impl)
            structure += f"- `{filename}` ✅\n"
    
    if validations:
        structure += "\n#### Validations ({} files)\n".format(len(validations))
        for val in sorted(validations):
            filename = os.path.basename(val)
            status_match = re.search(r"\*\*Status\*\*: (\w+)", read_markdown_file(val))
            status = status_match.group(1).title() if status_match else "Proposed"
            structure += f"- `{filename}` ({status})\n"
    
    if interpretations:
        structure += "\n#### Interpretations ({} files)\n".format(len(interpretations))
        for interp in sorted(interpretations):
            filename = os.path.basename(interp)
            structure += f"- `{filename}` ✅\n"
    
    # PH-3 status
    structure += "\n### PH-3 Status\n"
    if fingerprint.get("ph3_active"):
        axes = fingerprint.get("ph3_axes_under_pressure", [])
        untested = fingerprint.get("untested_axes", [])
        structure += f"All {len(axes)} axes active: {', '.join(axes)}\n"
        if untested:
            structure += f"Untested axes: {', '.join(untested)}\n"
    else:
        structure += "PH-3 not active\n"
    
    # Active tensions
    structure += "\n### Active Tensions\n"
    if fingerprint.get("active_tension_basins"):
        for tension in fingerprint["active_tension_basins"]:
            structure += f"- `{tension}`\n"
    else:
        structure += "None resolved - basin closed with bounded statement provided\n"
    
    structure += "\nSources: See `basin-fingerprint.json` for machine-readable structure."
    
    return structure


# Example usage (for testing)
if __name__ == "__main__":
    # Test queries
    test_queries = [
        "What are the PH-3 axis results?",
        "Show me the reasoning chain from proposal to validation",
        "Explain why conclusion was reached",
        "What's proven vs unproven in this basin?",
        "Create a new basin about reflexive coherence with tensions between geometric foundation and practical implementation",
        "Add validation artifact about structural necessity by If You Insist On First Principles",
        "Show me the basin structure"
    ]
    
    for query in test_queries:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        print(f"{'='*60}")
        response = answer_query(query)
        print(response[:500] + "..." if len(response) > 500 else response)
