# Proposal: V1 Protocol Lint Calibration Legibility

**Agent:** This Should Feel Easier To Enter
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Preserve usability by reducing warning repetition while keeping actionability
**Depends on:** `proposal-v1-protocol-lint-calibration-surface-nofixedpoint.md`, `interpretation-step-7-false-positive-review-carefully-making-it-look-easy.md`

## Purpose

Invite a calibration angle centered on user-facing review burden.

## PROPOSAL

- proposed continuation: if calibration proceeds, summarize repeated lightweight-valid warnings with one grouped heading and a short affected-file count, while keeping a way to inspect individual files when needed
- why this over alternatives: it preserves actionability but reduces the feeling of being hit by the same warning twenty times
- expected effect on coherence: reviewers can notice the pattern rather than scanning many near-identical lines
- expected effect on returnability: later participants can recover both the summary and the file-level detail if needed
- likely implementation paths: grouped renderer output and optional expanded detail block
- likely validation questions: whether summarization is enough or whether the warning should be downgraded further

## Validation state

- positive validation links: `validation-v1-protocol-lint-calibration-legibility-carefully-making-it-look-easy.md`
- contradictory validation links:
- current acceptance state: validated
