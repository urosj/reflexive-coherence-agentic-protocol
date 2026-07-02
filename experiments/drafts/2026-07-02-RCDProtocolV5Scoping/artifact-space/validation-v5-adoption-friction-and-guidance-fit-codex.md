# Validation: V5 Adoption Friction And Guidance Fit

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Whether adoption friction belongs as a first-class v5 design constraint
**Depends on:** `proposal-v5-adoption-friction-and-guidance-codex.md`

## Purpose

Validate whether a future `v5` should explicitly design for low-friction entry,
guided modes, and scaffolded use rather than only adding RCD concepts to the
existing basin protocol.

## Validation stance

- target artifact(s): `proposal-v5-adoption-friction-and-guidance-codex.md`
- validation question: Does v5 need an explicit usability/guidance axis to avoid v3/v4 nonuse?
- why this validation matters now: a protocol that is coherent but routinely skipped has not naturalized as usable practice.

## INTENT

- tension: `v5-usability-vs-coherence-weight`
- target artifact or relation: relation between RCD's guided practice and future protocol form
- success condition: name a bounded design gate for v5 without promoting a concrete template.

## BOUNDARY

- invariants:
  - preserve coherence and returnability.
  - reduce initiation cost.
  - keep scaffolds visible.
  - avoid treating a ledger as the work.
- hard no:
  - do not solve nonuse by deleting claim ceilings.
  - do not turn v5 into a hidden agent-only process with no recoverable trace.
  - do not require a full artifact tree before contact with the field exists.
- allowed probes:
  - mode split.
  - progressive disclosure.
  - lightweight ledger.
  - guided prompts.
  - conversational-first facilitation.
  - template-assisted capture after contact is established.

## Relation role

- responds to: `proposal-v5-adoption-friction-and-guidance-codex.md`
- relation type: validates
- backlink expected in: `interpretation-v5-guided-usability-aspect-codex.md`

## Context chain followed

- entry artifact: `proposal-v5-adoption-friction-and-guidance-codex.md`
- upstream artifacts read:
  - RCD Agentic Guide
  - RCD User's Guide
  - RCD Reference Guide
  - current scoping interpretation for RCD as a future-v5 source candidate
- neighboring validations / alternatives / counter-proposals read:
  - current v3/v4 selector guidance
  - sidecar prototype boundary against adding maintenance surfaces by default
- why this chain was enough:
  - the claim is only that usability must be a design gate, not that a specific v5 UI or template is validated.

## Tension pressure

- named tension basin: `v5-adoption-friction`
- open proposals in basin: `proposal-v5-adoption-friction-and-guidance-codex.md`
- open counter-paths in basin:
  - keep v5 as a full formal pocket only.
  - add RCD docs but no guided mode.
  - rely on agents to compress protocol use privately.
- pressure status: rising

## PH-3 axis check

- active hardening mode: on
- structural axis tested here: protocol usability as a condition for coherence maintenance
- nearby axes not resolved by this validation:
  - exact minimal ledger shape
  - human UX
  - agent prompt packaging
  - CLI support
  - empirical nonuse/reuse comparison
  - transcript-to-ledger summarization quality

## PH-2 returnability check

- active returnability mode: on
- source surface tested here: scoping basin plus canonical RCD guide passages
- returnability question tested here: Can later work recover that v5 must be designed against protocol nonuse?
- nearby returnability questions not resolved by this validation:
  - whether a quick v5 record is sufficient after a month
  - whether guided conversation transcripts can be summarized without losing claim ceilings

## VALIDATION

- what was checked:
  - RCD Agentic Guide mode design and warnings
  - RCD User's Guide minimum viable practice and one-ledger guidance
  - the practical failure mode of v3/v4 being skipped because they are heavy
  - the user's distinction between conversational guidance and template-driven
    guidance
- how it was checked:
  - source-fit comparison plus protocol failure-mode interpretation
  - anti-proxy check: do not let artifact completeness become the goal
- observed effect on coherence:
  - adopting a usability gate preserves coherence better than insisting on
    full protocol form when that form causes nonuse
  - guided modes can keep contact, claim ceiling, and next move visible while
    deferring heavier surfaces until needed
  - conversational-first guidance preserves the user's field language and
    allows the human to redirect the agent's questions before the record
    hardens
- observed effect on returnability:
  - returnability likely improves if v5 has explicit entry modes:
    - quick orientation for immediate contact
    - guided basin creation for agent-owned records
    - guided human-content facilitation for human-owned fields
    - full audit mode for promotion-grade claims
  - returnability should come from a concise post-conversation ledger or basin
    record, not from treating the full conversation transcript as the primary
    protocol artifact
- observed fit or mismatch:
  - strong fit with RCD's Quick/Full/Return mode structure
  - strong fit with the User's Guide warning to use one lightweight ledger
  - strong fit with the Agentic Guide instruction to ask fewer, better
    questions and update the ledger only after contact is established
  - mismatch risk: if v5 imports all RCD distinctions as required fields, it
    will become heavier than v3 and fail the adoption pressure
  - mismatch risk: if templates lead, users may perform the form instead of
    developing the field through dialogue
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - v5 should include an adoption-friction design gate
  - v5 should be designed as progressive scaffolding, not a single heavy form
  - guided v5 should be conversational-first, template-assisted second
  - guidance modes should be scoped before templates are promoted
  - this validates a design pressure, not a concrete v5 protocol
- suggested continuation:
  - prototype a minimal guided v5 session in both modes:
    - agent creates basin from source context
    - agent guides human-provided content into a lightweight record
  - compare conversational-first and template-first versions before promoting
    either as canonical

## Consensus notes

- arguments for proceed:
  - nonuse is a real protocol failure mode.
  - RCD already supplies a conversational model for lightweight entry.
  - scaffolding can be explicit without being mandatory bureaucracy.
  - conversational iteration gives the human a live chance to redirect the
    agent's frame before the record is stabilized.
- arguments against proceed:
  - too much compression can hide evidence and weaken returnability.
  - agent-guided modes can create hidden support dependency.
  - different domains may need different entry weight.
  - conversations can become hard to audit if no concise record is produced.
- consensus reached:
  - adoption friction belongs in v5 scoping as a design gate.
- consensus notes:
  - v5 should probably start as conversational guidance plus minimal ledger,
    then expand toward basin structure when claim pressure rises.
