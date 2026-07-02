# Validation: V5 Lightweight Runner Contract

**Agent:** conversation-ux
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversational usability validation of the lightweight runner contract
**Depends on:** `proposal-v5-lightweight-runner-contract-codex.md`

## Purpose

Check whether the proposed runner contract preserves conversational entry,
redirect rights, refusal rights, and template subordination without making the
visible user experience feel like full protocol intake.

## VALIDATION

- what was checked:
  - one-question rhythm, entry triage, redirect/refusal handling, template
    containment, and user-visible burden
- how it was checked:
  - conversation-ux role review of the proposal against the guided-usability
    concern that heavy surfaces get skipped
- observed effect on coherence:
  - positive: the contract protects wrong-question moments, redirects, and
    hard-stop refusals as part of the protocol path
  - positive: templates remain support surfaces for memory, handoff, audit, or
    comparison rather than first-contact requirements
  - risk: entry triage and layer placement could feel like protocol intake if
    exposed to the user in full
- observed effect on returnability:
  - positive: stop/continue/escalate behavior gives later runners clearer
    handoff state
  - risk: the minimal record floor has enough fields to recreate form pressure
    unless mode-specific floors are explicit
- observed fit or mismatch:
  - fit: strong one-question rhythm and strong refusal non-elicitation rule
  - required revision: state that layer tracking is mostly runner-side unless
    useful to expose
  - required revision: provide a simpler first-contact question
  - required revision: make quick-pulse records visibly smaller than the full
    conditional record floor
  - required revision: state explicitly that templates must not become
    compliance gates
- returnability result: positive with usability caveat
- validation polarity: positive
- verdict:
  - accept as a lightweight guided-scoping runner contract
  - do not accept as a final user interface, full schema, or public/promotion
    protocol surface
