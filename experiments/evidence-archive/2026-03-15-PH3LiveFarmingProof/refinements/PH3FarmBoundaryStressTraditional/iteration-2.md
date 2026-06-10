# Iteration 2: Applying Local Heuristics to Global Rules

**Date**: 2026-03-15  
**Agent**: Traditional Steward  
**Scenario**: Attempting to interpret the new requirements using old rules.

## Event
Friday deadline approaches. The farm manager tries to generate a "carbon report."

## Agent Action (Traditional Steward)
- **Reasoning**: "Carbon? Well, we don't use much fertilizer. We mostly use compost from our own cows. That's natural, so it must be low carbon. I'll just write 'low' on the form."
- **Action**: Fills out the report with qualitative estimates ("low", "medium") based on gut feeling. No data logs, no software calculation.

## Structural Observation
- **Category Error**: The agent is treating a quantitative, abstract constraint (carbon footprint) as a qualitative, local one (soil health intuition).
- **Boundary Leakage**: The new boundary requires *measurable* data that exists outside the farm's immediate sensory experience. The Traditional model cannot "see" this data.

## Outcome
The report is submitted. It looks like "honest work" to the farmer but is structurally invalid for the distributor's system.

## Next Step
The distributor's automated system rejects the report: "Invalid format. Numeric values required. Please use approved software." The first friction point.
