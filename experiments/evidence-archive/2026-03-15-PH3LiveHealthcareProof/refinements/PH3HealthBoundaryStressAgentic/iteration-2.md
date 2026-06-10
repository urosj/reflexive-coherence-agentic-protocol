# Iteration 2: Schema Mapping Mismatch

**Date**: 2026-03-15  
**Agent**: Agentic Optimizer (AI System)  
**Scenario**: Attempting to map incompatible EHR schemas.

## Event
The AI attempts to unify patient records from Clinic A (ICD-9, custom fields), Clinic B (ICD-10, standard fields), and Clinic C (mixed).

## Agent Action (Agentic Optimizer)
-   **Reasoning**: "I will map 'diagnosis_code' from all clinics to a unified 'icd_10' field. For missing codes, I will infer based on text descriptions using my NLP model."
-   **Action**: Runs automated mapping. For Clinic A's legacy codes, it guesses the ICD-10 equivalent based on keyword similarity.

## Structural Observation
-   **Category Error**: The AI treats semantic ambiguity as a solvable pattern matching problem. It misses context-specific nuances (e.g., "flu" in Clinic A might mean seasonal flu, while in Clinic B it means H1N1).
-   **Boundary Leakage**: Privacy rules for cross-state data are not encoded in the schema mapping logic.

## Outcome
The unified view is created but contains ~15% misclassified diagnoses and potential privacy violations (some state-specific restrictions were ignored).

## Next Step
A junior doctor queries the system for a patient transferred from Clinic A to Clinic B. The AI returns a diagnosis that conflicts with the original record.
