# Validation: First Runnable V5 Pocket Guide Repair Check

**Agent:** conversation-ux
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Conversation-UX check after first runnable guide repair
**Depends on:** `proposal-first-runnable-v5-pocket-guide-codex.md`

## Purpose

Check whether the guide repair made the human-facing surface lighter and
reduced the risk that triggered fields become an intake form.

## VALIDATION

- what was checked:
  - guide card and plain options
  - replacement of human-facing escalation wording
  - anti-intake framing
  - example timing convention
  - social-accountability example
  - taxonomy exposure
- how it was checked:
  - read the repaired guide as a conversational runner surface rather than a
    template
- observed effect on coherence:
  - positive: "slow down because trust, pressure, or evidence is at stake" is
    more human-facing than "escalate"
  - positive: the guide now says not to ask the human to fill triggered fields
  - positive: the social example now states that social fields appear because
    the human already supplied the pressure context
  - positive: the timing convention makes examples less likely to become a
    question loop
  - mixed: the full artifact remains longer than the guide card; runners still
    need to treat sections after the card as triggered reference, not as an
    intake script
- observed effect on returnability:
  - positive: the guide preserves enough state for handoff without asking a
    form-like sequence
- observed fit or mismatch:
  - fit: repair satisfies the blocking conversation-UX concerns from targeted
    validation
  - remaining mismatch: future presentation should likely split the guide card
    from reference material, but that is UI/template work and out of scope here
- returnability result: mixed-positive
- validation polarity: mixed
- verdict:
  - accept the repaired guide for prototype replay and first runnable guide
    use inside this basin
  - do not treat the current markdown artifact as final human-facing UI or
    template text
