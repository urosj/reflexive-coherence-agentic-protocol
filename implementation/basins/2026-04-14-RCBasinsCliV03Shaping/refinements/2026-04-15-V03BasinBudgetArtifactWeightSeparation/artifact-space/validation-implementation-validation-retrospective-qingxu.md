# Validation: Implementation Validation Retrospective

**Agent:** Qingxu
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Record the implementation-validation miss that let split mode retain artifact `budget` fields, and connect that miss to the protocol additions now requiring negative invariants and live produced-state inspection.
**Depends on:** `implementation-basin-budget-artifact-weight-split-qingxu.md`, `interpretation-implementation-split-validation-synthesis-qingxu.md`

## Purpose

Make the implementation-validation miss explicit as protocol knowledge rather than leaving it implicit in the later fix. The split-mode branch survived locally, but its first validation line still missed one important exclusivity drift: split mode zeroed artifact `budget` instead of removing it entirely. This retrospective records what failed, why it failed, and what was tightened in the protocol because of it.

## VALIDATION

- what was checked:
  - the gap between the refined split-mode design and the first implementation-validation pass
  - the exact drift that survived the first validation line:
    - artifact nodes in split mode still carried `budget: 0.0`
  - the validator prompts, implementation checks, and protocol surfaces used in that pass
  - the protocol additions now written back into:
    - `protocols/v3/experiment-start-guide.md`
    - `implementation/specifications/implementation-iteration-checklist.md`
    - `protocols/v3/templates/validation.template.md`
- how it was checked:
  - compared the refined descendant semantics against the actual split-mode code path and produced graph state
  - checked how the earlier implementation validators were framed
  - identified whether the miss came from a missing axis, a missing invariant, or a missing live-state check
- observed effect on coherence:
  - positive: the basin structure did not silently absorb the drift; the mismatch became visible and forced a real correction
  - positive: the correction path was small and local once the real invariant was stated clearly
  - mixed: the first implementation-validation pass was too permissive because it validated coherence of code/spec/tests without validating semantic exclusivity strongly enough
- observed effect on returnability:
  - positive: the retrospective now makes the miss legible for later readers instead of leaving the correction as unexplained churn
  - positive: future implementation basins now have stronger startup and validation guidance for this exact class of problem
  - mixed: without the new protocol write-back, another basin could have repeated the same error under a different field name
- observed fit or mismatch:
  - fit: the miss does not justify a new PH-3 axis; it fits better as a missing validation pattern inside the current protocol
  - fit: the correct repair is explicit negative invariants plus at least one live produced-state inspection
  - mismatch: the original validation line asked mostly `does the new thing work?` and not strongly enough `what old thing must now be absent?`
- returnability result: mixed-positive
- validation polarity: mixed-positive
- verdict:
  - the implementation-validation miss was real and preventable
  - what failed was not the split design itself, but the protocol pattern used to validate the implementation
  - the right prevention is now recorded explicitly:
    - implementation validation must check both positive capability and negative exclusivity
    - at least one validator must inspect a live produced state
    - semantic predecessor basins must hand off executable positive and negative invariants into implementation validation
  - this retrospective should be treated as part of the basin’s local closure because it explains why the protocol guidance was tightened after the split-mode correction
