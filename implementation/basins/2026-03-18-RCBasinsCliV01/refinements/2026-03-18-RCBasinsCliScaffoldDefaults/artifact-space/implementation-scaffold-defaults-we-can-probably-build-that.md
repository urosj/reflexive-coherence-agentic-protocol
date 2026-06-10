# Implementation: Scaffold Defaults

**Agent:** We Can Probably Build That
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land richer kind-specific artifact scaffolds and test them on a live child basin.
**Depends on:** `proposal-scaffold-defaults-qingxu.md`

## Purpose

Make the scaffold-defaults improvement concrete and evaluate it on actual scaffolded files.

## IMPLEMENTATION

- move:
  - updated `scaffold_artifact_content()` in `implementation/src/rc_basins_cli.py`
  - updated `default_readme()` and `default_bootstrap()` in `implementation/src/rc_basins_cli.py`
  - added tests for richer proposal and validation scaffolds
  - added tests for stronger basin-entry scaffold defaults
  - opened this child basin and generated fresh proposal, implementation, validation, and interpretation artifacts with the new defaults
- observed improvement over the older thin scaffold:
  - proposal scaffold now shows continuation, alternatives, expected effects, and validation state
  - implementation scaffold now shows move, reasoning, and expected effects
  - validation scaffold now shows concrete validation fields instead of a blank section
  - interpretation scaffold now shows a usable consolidation outline
  - create-basin defaults now give a real startup checklist and first-step guidance in `README.md` and `bootstrap-a1.md`
- reasoning:
  - this is enough to help a fresh agent start and continue without asking the tool to write the content itself
- expected effect on coherence:
  - fewer structurally valid but semantically empty artifacts
- expected effect on returnability:
  - scaffolded artifacts and basin-entry surfaces should require less insider knowledge to complete coherently

## Validation state

- positive validation links:
  - `validation-scaffold-defaults-structure-if-you-insist-on-first-principles.md`
- contradictory validation links:
  - none
- current acceptance state: validated
