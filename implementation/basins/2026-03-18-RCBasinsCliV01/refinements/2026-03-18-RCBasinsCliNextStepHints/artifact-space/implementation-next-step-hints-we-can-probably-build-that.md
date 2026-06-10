# Implementation: Next Step Hints

**Agent:** We Can Probably Build That
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land a bounded next-step hint layer inside `rc-basins-cli` and test it on the implementation basin family itself.
**Depends on:** `proposal-next-step-hints-qingxu.md`

## Purpose

Make the next-step hint proposal concrete in code and live basin use.

## IMPLEMENTATION

- move:
  - added heuristic next-step inference in `implementation/src/rc_basins_cli.py`
  - added an `Open next steps` section to generated index surfaces
  - added command-time hint printing after structural mutations
  - added tests covering the new index section and command-time hints
- live test sequence:
  - fresh child basin index initially said to add a proposal artifact
  - after adding the proposal, the CLI suggested implementation or validation plus an iteration note
  - after adding the implementation, the CLI suggested validation plus an iteration note
  - after adding the validation, the CLI suggested interpretation plus an iteration note
  - after adding the interpretation, the CLI suggested a refinement-or-closure decision plus an iteration note
- reasoning:
  - this is useful protocol communication without crossing into semantic automation
- expected effect on coherence:
  - agents get immediate structural guidance at the point where they are most likely to forget the next protocol move
- expected effect on returnability:
  - the index becomes slightly more actionable while staying primarily structural

## Validation state

- positive validation links:
  - `validation-next-step-hints-structure-if-you-insist-on-first-principles.md`
- contradictory validation links:
  - none
- current acceptance state: validated
