# Protocol Context Pass

**Agent:** No Fixed Point
**Date:** 2026-03-10
**Status:** Draft
**Scope:** Reusable startup context-pass guidance for new experiment basins

## Purpose

This file defines a bounded startup context pass that can be used before the first proposal in a new basin.

Its job is to reduce startup context drift without turning every basin into heavy ceremony.

## Core rule

Before the first proposal in a new basin, choose a context-pass mode:

- `lightweight`
- `full`

Record the chosen mode and the reason for choosing it.

## Why this exists

Startup drift tends to appear when agents must implicitly decide:

- what the real tension is
- how much branching pressure is reasonable
- whether local rules may conflict with reusable protocol rules

The context pass makes those startup choices visible early.

## Mode definitions

### Lightweight mode

Use lightweight mode when the basin is simple enough that a full startup pass would mostly add ritual.

Lightweight mode still requires:

- one named startup tension or question
- one explicit grounding factor for the initial divergence budget
- one explicit rule-conflict check result
- one recorded mode choice

This can be recorded briefly in the bootstrap, iteration note, startup log, or a dedicated context-pass record.

### Full mode

Use full mode when startup ambiguity or downstream risk is high enough that the basin needs stronger grounding before the first proposal.

Full mode should leave an explicit record of:

- named tension
- symptoms or cues already visible at startup
- budget grounding factors
- rule-conflict check result
- chosen mode
- why full mode was used

## Gating criteria

Use `full` mode when at least `2` of the following are true at startup:

1. `4` or more active identities or participants are expected to contribute early.
2. The startup tension has `medium` or `high` severity, ambiguity, or persistence.
3. The basin is likely to add or reinterpret local rules beyond obvious reuse of the current protocol layer.
4. The basin is likely to run longer than `3` iterations or to open multiple concern chains early.
5. Protocol-level write-back already looks plausible from the start.

Use `lightweight` mode when fewer than `2` of those criteria apply and the basin is tightly scoped.

## Hard boundaries

- Do not use vague reasoning like "it felt complex" as the only reason for full mode.
- Do not force full mode for every basin.
- Do not skip recording the chosen mode.
- Do not use the context pass as black-box startup automation.

## Mid-basin escalation

If a basin started in `lightweight` mode, run a late full pass when one of these becomes true:

- startup assumptions proved wrong and now need explicit repair
- a rule-conflict risk appears
- multiple early branches appear around the startup framing itself
- the basin becomes a plausible write-back candidate

When this happens, record the escalation explicitly in the next iteration note and local summaries.

## Minimal recording requirement

Every basin using the context pass should leave at least:

- `context_pass_mode_used`: `lightweight` or `full`
- `gating_factors`: the criteria that triggered the chosen mode
- `budget_grounding`: at least one grounding factor
- `rule_conflict_check`: `none-found` | `found` | `not-yet-complete`

## Suggested support surface

When a machine-readable startup record is useful, create a local support artifact such as:

`artifact-space/context-pass-record.json`

using the template in `templates/context-pass-record.template.json`.

## Expected effect

- better startup returnability
- less arbitrary branching setup
- fewer hidden local-rule conflicts
- more explicit justification for when startup rigor is light versus heavy
