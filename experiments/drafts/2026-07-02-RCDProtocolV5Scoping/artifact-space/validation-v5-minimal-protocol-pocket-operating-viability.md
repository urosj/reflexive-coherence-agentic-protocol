# Validation: V5 Minimal Protocol Pocket

**Agent:** operating-viability
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Operating-viability validation of the minimal v5 protocol pocket proposal
**Depends on:** `proposal-v5-minimal-protocol-pocket-codex.md`

## Purpose

Check whether the proposed minimal `v5` pocket is operationally viable,
low-burden, maintainable, and clear enough to prototype without creating a new
bureaucracy.

## VALIDATION

- what was checked:
  - five-move loop
  - repository artifact set
  - minimum record
  - maintenance burden
  - non-replacement claim
- how it was checked:
  - operating review against adoption-friction constraints and current
    protocol-pocket maintenance patterns
- observed effect on coherence:
  - positive: the five-move loop is light enough for real use
  - positive: claim ceiling and escalation boundaries protect `v3`/`v4` from
    silent absorption
  - mixed: routing labels must align with compact guide mode names to avoid
    drift
- observed effect on returnability:
  - mixed-positive: the record shape is mostly maintainable, but needs sharper
    `mode`/`placement` semantics
- observed fit or mismatch:
  - fit: trigger-only fields and a five-file repository set resist ledger
    capture
  - mismatch: the five files are viable only if `RunnerGuide.md` is the
    primary use surface and the rest are references
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - accept as the first prototype target for a minimal `v5` pocket
  - do not accept as final `protocols/v5` guidance before repairs and at least
    one live replay pass

## Required Repairs Before Acceptance

- define the canonical `next_allowed_action` values in the pocket or point to
  one canonical source
- clarify `mode` versus `placement` with one sentence and one example
- state that only the runner card is first-contact required reading
- add a bureaucracy guard: if light use recreates basin machinery, route to
  `v3`/`v4` instead of expanding `v5`
- include one minimal example showing claim ceiling, route choice, record
  floor, and stop/escalate behavior
