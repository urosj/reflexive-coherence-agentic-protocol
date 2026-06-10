# Bootstrap A1: RC Basins CLI Usability Pass

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `.`

## Purpose

Observe whether the hint layer meaningfully reduces the amount of insider knowledge needed to continue a basin.

## Source surfaces

- `../../implementation/src/rc_basins_cli.py`
- `../../implementation/specifications/rc-basins-cli-v0.1.md`
- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

## Active tensions

- `rc-basins-cli-hint-usability`
- `rc-basins-cli-refinement-or-closure`

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- coherent graph structure
- synchronized support surfaces
- hints that help choose the next move without taking over semantic authorship
