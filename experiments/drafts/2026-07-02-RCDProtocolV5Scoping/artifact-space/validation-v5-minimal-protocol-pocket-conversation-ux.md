# Validation: V5 Minimal Protocol Pocket

**Agent:** conversation-ux
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversational usability validation of the minimal v5 protocol pocket proposal
**Depends on:** `proposal-v5-minimal-protocol-pocket-codex.md`

## Purpose

Check whether the proposed minimal `v5` pocket remains conversational-first,
avoids taxonomy-first intake, and protects redirect/refusal behavior.

## VALIDATION

- what was checked:
  - first-contact wording
  - user-facing route choices
  - taxonomy exposure risk
  - redirect/refusal preservation
  - minimum record burden
- how it was checked:
  - conversation-UX review of the proposal against the prior compact runner
    guide and refusal/re-entry findings
- observed effect on coherence:
  - positive: the proposal keeps first contact light and conversational
  - positive: it rejects taxonomy-first intake and uses plain-language choices
  - mixed: redirect/refusal protection is present but too implicit in this
    proposal compared with the runner contract
- observed effect on returnability:
  - mixed-positive: the minimum record is small enough for human use, but not
    yet demonstrated through redirect, refusal, or escalation examples
- observed fit or mismatch:
  - fit: claim ceiling and heavier-route decisions protect `v3`/`v4`
  - mismatch: `placement` labels could leak taxonomy unless explicitly marked
    runner-side
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as a promising minimal `v5` pocket shape for prototype design
  - do not accept as final protocol text or user-facing guidance

## Required Repairs Before Acceptance

- add explicit `next_allowed_action` enum semantics:
  `ask_one`, `continue_light`, `preserve_only`, `handoff_only`, `escalate`,
  `closed`
- carry forward refusal and redirect forbidden moves from the runner contract
- state that taxonomy labels stay runner-side unless useful to expose
- add one minimal human-facing example covering normal use plus
  redirect/refusal preservation
- use a plainer default first-contact line, or make the abstract one optional
