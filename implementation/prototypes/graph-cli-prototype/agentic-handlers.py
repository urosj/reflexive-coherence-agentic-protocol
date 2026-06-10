#!/usr/bin/env python3
"""
Minimal Agentic-First Implementation Handlers

Purpose: Simple Python functions that read basin files and answer common queries.
Every output includes file references for human verification.

Usage: Call these functions from any agent context (OpenClaw subagents, chat interface)
No custom CLI/API required - just natural language queries via existing chat interface.
"""

import json
import os
from pathlib import Path

# Configuration
BASIN_ROOT = "graph-eval"
ARTIFACT_SPACE = f"{BASIN_ROOT}/artifact-space"


def read_json_file(filepath):
    """Read JSON file and return parsed content."""
    with open(filepath, 'r') as f:
        return json.load(f)


def read_markdown_file(filepath):
    """Read markdown file and return content."""
    with open(filepath, 'r') as f:
        return f.read()


def find_files_by_pattern(pattern, directory=ARTIFACT_SPACE):
    """Find all .md files matching pattern in artifact-space."""
    import glob
    return glob.glob(f"{directory}/{pattern}.md")


def extract_ph3_axis_section(content, axis_name):
    """Extract PH-3 axis section from validation content."""
    # Simple regex to find axis sections
    import re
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
    
    # Route to appropriate handler
    if "reasoning chain" in query_lower and "from" in query_lower and "to" in query_lower:
        return handle_reasoning_chain(query)
    
    elif "ph-3 axis results" in query_lower or "ph-3 results" in query_lower:
        return handle_ph3_axis_results()
    
    elif "explain why" in query_lower and ("conclusion" in query_lower or "was reached" in query_lower):
        return handle_conclusion_explanation(query)
    
    elif "proven vs unproven" in query_lower or "what's proven" in query_lower:
        return handle_proven_unproven()
    
    else:
        return f"I don't understand that query. Try one of these:\n\n" \
               "- \"Show me the reasoning chain from proposal X to validation Y\"\n" \
               "- \"What are the PH-3 axis results?\"\n" \
               "- \"Explain why conclusion X was reached\"\n" \
               "- \"What's proven vs unproven in this basin?\""


def handle_reasoning_chain(query):
    """Handle reasoning chain tracing queries."""
    # Extract source and target from query (simplified parsing)
    # In production, would use more sophisticated NLP
    
    fingerprint = read_json_file(f"{BASIN_ROOT}/basin-fingerprint.json")
    
    # Find relevant files based on fingerprint dependencies
    depends_on = fingerprint.get("depends_on", [])
    
    narrative = "## Reasoning Chain\n\n"
    narrative += f"**Source**: `basin-fingerprint.json` shows basin depends on:\n"
    
    for i, file in enumerate(depends_on):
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
    # Find all validation files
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
    # Find interpretation file
    interpretations = find_files_by_pattern("interpretation-*")
    
    if not interpretations:
        return "No interpretation files found in artifact-space."
    
    interp_file = interpretations[0]  # Take first one
    
    content = read_markdown_file(interp_file)
    
    # Extract key sections (simplified)
    summary = f"## Conclusion Explanation\n\n" \
              f"**Source**: `{os.path.basename(interp_file)}\n\n"
    
    # Find "Final Bounded Statement" section
    import re
    match = re.search(r"## Final Bounded Statement.*?(?=## |\Z)", content, re.DOTALL)
    if match:
        summary += match.group(0) + "\n\n"
    
    summary += "**Contributing validations**: See `basin-fingerprint.json#validation_state` for links.\n" \
               "Sources: See individual files linked above."
    
    return summary


def handle_proven_unproven():
    """Handle proven vs unproven queries."""
    # Find interpretation file
    interpretations = find_files_by_pattern("interpretation-*")
    
    if not interpretations:
        return "No interpretation files found in artifact-space."
    
    interp_file = interpretations[0]
    content = read_markdown_file(interp_file)
    
    summary = f"## What's Proven vs Unproven\n\n" \
              f"**Source**: `{os.path.basename(interp_file)}\n\n"
    
    # Extract sections (simplified regex)
    import re
    
    proven_match = re.search(r"### What's Proven.*?(?=### |\Z)", content, re.DOTALL)
    unproven_match = re.search(r"### What's Unproven.*?(?=### |\Z)", content, re.DOTALL)
    
    if proven_match:
        summary += "### What's Proven ✅\n\n" + proven_match.group(0) + "\n\n"
    
    if unproven_match:
        summary += "### What's Unproven ⚠️\n\n" + unproven_match.group(0) + "\n\n"
    
    summary += "**Full bounded statement**: See `interpretation-results-hybrid-graph.md` for complete analysis.\n" \
               "Sources: See individual files linked above."
    
    return summary


# Example usage (for testing)
if __name__ == "__main__":
    # Test queries
    test_queries = [
        "What are the PH-3 axis results?",
        "Show me the reasoning chain from proposal to validation",
        "Explain why conclusion was reached",
        "What's proven vs unproven in this basin?"
    ]
    
    for query in test_queries:
        print(f"\n{'='*60}")
        print(f"Query: {query}")
        print(f"{'='*60}")
        response = answer_query(query)
        print(response)
