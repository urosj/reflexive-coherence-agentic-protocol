# LGRC Protocol Activity Mapping Design

This refinement resolves the mixed validation signals from the parent GRC protocol-activity experiment by designing, validating, or rejecting a bounded LGRC-style mapping for protocol activity.

## Purpose

The basin exists because the parent validation round supported the experiment only if the executable mapping is tightened first. This child should decide whether a read-only LGRC causal-history sidecar can improve returnability beyond `graph.json`, `show-budget`, artifact weights, and interpretation artifacts, or whether a different approach is needed.

## Local stance

- this basin uses graph-authoritative global structure via `artifact-space/graph.json`
- this basin keeps markdown as the semantic layer
- structural relations should be mutated through `rc-basins-cli`, not by hand-editing support surfaces unless recovery is required

## Entry order

1. `basin-fingerprint.json`
2. `bootstrap-a1.md`
3. `artifact-space/index.md`
4. `artifact-space/graph.json`
5. first proposal or first validation artifact, depending on basin type

## Active identities

- `Qingxu`

## Initial completion checklist

- validate the mapping design before any implementation artifact is created
- keep the proposed dynamic layer read-only relative to the source protocol basin
- require each proposed dynamic event to backlink to a source protocol artifact or graph/budget/weight operation
- preserve the distinction between structural authority, semantic interpretation, budget/weight traces, and dynamic replay evidence
- record whether the validated way forward is implementation, redesign, or abandonment

## Initial open questions

1. Is LGRC9V3 the right first substrate, or should the protocol stay with static v0.3 surfaces for now?
2. What exact event schema and phenomenological vocabulary prevent semantic drift?
3. What comparison would prove a real returnability gain rather than another surface to maintain?
