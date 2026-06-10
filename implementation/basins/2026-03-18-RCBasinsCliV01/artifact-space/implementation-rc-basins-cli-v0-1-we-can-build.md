# Implementation: RC Basins CLI V0.1

**Agent:** We Can Probably Build That
**Date:** 2026-03-18
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Land the first bounded `rc-basins-cli` code slice under `implementation/src/`.
**Depends on:** `proposal-rc-basins-cli-v0-1-qingxu.md`

## Purpose

Make the `rc-basins-cli v0.1` proposal concrete as executable implementation work.

## IMPLEMENTATION

- move:
  - added `implementation/src/rc_basins_cli.py`
  - added `implementation/src/rc_basins_graph_schema_v0_1.json`
  - added `implementation/src/tests/test_rc_basins_cli.py`
  - extended `implementation/src/rc_basins_cli.py` with bounded next-step hinting
  - extended `implementation/src/rc_basins_cli.py` with richer kind-specific artifact scaffolds
  - extended `implementation/src/rc_basins_cli.py` with stronger `README.md` and `bootstrap-a1.md` scaffold defaults for newly created basins
  - fixed numeric iteration ordering in rebuilt index surfaces
  - added descriptive top-level and subcommand `--help` output
  - added misplaced-artifact detection in structural validation and `init-graph`
  - added misplaced-iteration detection in structural validation
  - added on-disk existence checks for `--depends-on` targets
  - added doc pointers in `--help` output so agents can jump from commands to local documentation
  - added `add-iteration` so the next iteration note can be created correctly at the basin root through the CLI
- reasoning:
  - the first useful landing is a bounded structural CLI rather than a broader operator shell
- expected effect on coherence:
  - graph mutation, support-surface rebuilds, and structural validation now live in one bounded tool
- expected effect on returnability:
  - large-basin structure should drift less because graph, index, and fingerprint updates are coordinated
- likely validation paths:
  - test the authority split and bounded scope
  - test whether the landing is practically useful enough for the next implementation step

## What landed

- command slice:
  - `create-basin`
  - `init-graph`
  - `add-artifact`
  - `relate`
  - `add-refinement`
  - `add-iteration`
  - `rebuild-index`
  - `rebuild-fingerprint`
  - `validate-structure`
  - `unlock`
- structural safety:
  - basin-family lock file
  - atomic writes for graph/index/fingerprint
  - bounded rollback behavior
  - explicit unlock path
- validation support:
  - graph schema checks
  - optional combined `protocol_lint.py` call through `validate-structure --validate-all`
  - graph bootstrap for previously recorded basin families through `init-graph`
  - advisory next-step hints in command output and generated index surfaces, including post-interpretation refinement-or-closure guidance
  - richer template-like artifact scaffolds for proposal, implementation, validation, and interpretation files
  - richer template-like basin-entry scaffolds for `README.md` and `bootstrap-a1.md`
  - descriptive command help for discovery of the structural workflow
  - local documentation pointers from help output into the spec, implementation basin, and protocol start guide
  - structural validation now catches artifact-like files outside `artifact-space/`
  - structural validation now also catches iteration files outside the basin root
  - dependency registration now refuses graph nodes whose files are missing on disk
  - iteration creation now has a bounded CLI path instead of relying only on hints

## What did not land

- `spider-walk`
- natural-language command parsing
- semantic graph inference from prose
- automatic PH-2 or PH-3 grading
- schema migration implementation beyond safe mismatch refusal
- strong enforcement of hinted next steps

## Completion boundary

- this `v0.1` slice is now complete enough for real example use
- further extension should wait for replay feedback rather than design appetite
- reopen only when live use exposes a bounded structural weakness
- the current feedback reopened the slice narrowly and was absorbed without changing the larger boundary

## Validation state

- positive validation links:
  - `validation-rc-basins-cli-v0-1-if-you-insist.md`
  - `validation-rc-basins-cli-v0-1-this-should-feel.md`
  - `validation-rc-basins-cli-v0-1-live-replay.md`
  - `validation-independent-review-current-state-independent-review.md`
- contradictory validation links:
  - none
- current acceptance state: validated
