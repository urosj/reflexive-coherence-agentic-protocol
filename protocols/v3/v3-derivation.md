# V3 Derivation

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Draft
**Scope:** How protocol v3 was derived and then refined across the first six experiment basins

## Purpose

This document explains how the early experiment basins changed the protocol and how later basins refined the reusable layer.

It exists so an agent can recover the reasoning path behind v3 instead of seeing only the final rules.

## Source basins

### 1. `2026-03-10-ExplorationProtocol`

This basin established the protocol's conceptual and structural basis:

- proposals, implementations, and validations as distinct aspects
- bidirectional relation traces
- experiment-first topology
- refinement basins
- `basin-fingerprint.json` as the orientation surface
- edit locks
- divergence budget and spark closure
- chain-first re-entry

It moved the protocol away from sign-off and instruction flow toward proposal-based cooperative communication.

### 2. `2026-03-10-ProtocolAutonomousProbe`

This basin stress-tested the protocol with five simulated identities.

It validated several rules in live use:

- relation reconciliation is needed to bound chain drift
- JSON is useful for compact agentic envelopes, but not as a replacement for markdown reasoning
- summary synchronization needs to be explicit
- validation is not the same thing as result interpretation

The last point is the main addition that distinguishes v3 from the earlier experiment bootstrap.

### 3. `2026-03-10-ProtocolV3PickupProbe`

This basin tested whether agents could continue from the reusable `protocols/` layer without a local instruction artifact.

It added:

- `protocol-fingerprint.json`
- `rule-registry.json`
- `entry-paths.md`
- `promotion-criteria.md`

That made the protocol pickup layer more than a thin summary surface.

### 4. `2026-03-10-ProtocolV3DeepProbe`

This basin turned several open meta-questions into actual refinement chains.

It added or clarified:

- grounded local divergence budgets instead of treating `3 / 2` as law
- interpretation as an aspect by default, with promotion triggers
- optional identity profiles
- an explicit machine-readable boundary

### 5. `2026-03-10-Tension`

This basin used the updated reusable protocol layer to resolve what `tension` means in live protocol use.

It added or clarified:

- tension as discovered obstruction to information flow
- a tension discovery loop
- experiential cues as part of tension evidence
- an escalation threshold for turning local tension into protocol work
- one optional structured tension register template

### 6. `2026-03-10-ProtocolContextEngineProbe`

This basin refined experiment startup itself.

It added or clarified:

- a reusable startup context pass
- explicit gating criteria for choosing lightweight versus full startup rigor
- one minimal machine-readable context-pass record shape
- mid-basin escalation from lightweight to full mode when startup assumptions fail

## What changed across the basins

### Stable carry-forward decisions

These ideas were strong enough in the first experiment to carry directly into v3:

- the experiment or live work area is the primary basin
- denser threads get local refinement basins
- artifact links are geometry
- acceptance is carried by positive validation links
- unresolved branching must be bounded
- concurrent editing needs visible local coordination

### Probe-proven additions

These ideas were strengthened or added because the autonomous probe exposed them in practice:

- relation reconciliation should be explicit, not assumed
- summary surfaces require explicit synchronization duties
- hybrid JSON/Markdown communication is better than trying to force one medium everywhere
- interpretation should be explicit when a concern resolves or a basin stops

### Pickup-layer additions

These ideas were added because the pickup probe showed that accumulated learning still needed better orientation surfaces:

- one machine-readable protocol fingerprint
- one explicit rule registry
- one task-based entry map
- one promotion-criteria surface

### Deep-probe additions

These ideas were added because the deeper refinement basin exposed open meta-rules in the protocol itself:

- divergence budgets should be grounded locally
- interpretation should remain an aspect by default
- identity tendencies can be exposed through optional profiles
- machine-readable artifacts need an explicit boundary

### Tension-basin additions

These ideas were added because live use needed a more honest protocol concept of tension:

- tensions are discovered, not only predicted
- branching pressure is only one type of tension
- experiential friction counts as evidence
- protocol escalation should be thresholded

### Context-pass additions

These ideas were added because the context-engine probe showed that startup guidance was still too implicit:

- startup context should be recorded before the first proposal when drift risk is real
- startup rigor should scale rather than stay purely ad hoc or universally heavy
- choosing startup mode should be gated by explicit criteria
- one compact machine-readable context-pass record can support returnability without replacing reasoning

## Why interpretation is explicit in v3

The first experiment had strong proposal, implementation, and validation semantics, but still left the meaning of a completed run too implicit.

The second experiment exposed that gap directly:

- a basin can validate moves successfully
- a basin can still fail to say what the completed result means

V3 therefore treats interpretation as part of completion rather than as an optional afterthought.

## Reduction rule used for v3

V3 is not a full copy of any one experiment basin.

It keeps only the rules that appear reusable across basins:

- entry logic
- move logic
- relation logic
- summary logic
- closure logic

It leaves experiment-local details, file names, and local concern chains in the experiment directories as evidence rather than protocol law.

## What v3 still does not settle

- whether grounded divergence-budget factors should eventually be calibrated across many basins
- whether context-pass gating thresholds should eventually become more quantitatively calibrated
- when interpretation should actually be promoted from aspect to species
- how much identity-profile vocabulary should be standardized across agent families
- how much more of the protocol pickup layer should become machine-readable

## Reading note

After this derivation note, read `v3-evidence-map.md` for the artifact-level evidence behind each major v3 rule.
