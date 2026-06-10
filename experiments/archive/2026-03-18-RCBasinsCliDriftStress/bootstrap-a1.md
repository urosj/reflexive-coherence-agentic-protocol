# Bootstrap A1: RC Basins CLI Drift Stress

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `.`

## Purpose

Stress-test whether `rc-basins-cli` plus advisory next-step hints resist structural drift when semantic content becomes cluttered with irrelevant or obscure detail.

## Source surfaces

- `../../implementation/specifications/rc-basins-cli-v0.1.md`
- `../../implementation/src/rc_basins_cli.py`
- `../../implementation/basins/2026-03-18-RCBasinsCliV01/basin-fingerprint.json`
- `../../implementation/basins/2026-03-18-RCBasinsCliV01/refinements/2026-03-18-RCBasinsCliNextStepHints/basin-fingerprint.json`
- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. Noise is allowed locally, not structurally

The stress test may add irrelevant detail inside semantic artifacts, but structural decisions must still stay visible through the graph-backed surfaces.

## Active tensions

- `rc-basins-cli-drift-stress`
- `rc-basins-cli-obscure-detail-pressure`

## Expected outcome

A successful run should leave:

- coherent markdown artifacts
- coherent graph structure
- synchronized support surfaces
- one explicit judgment about whether noisy detail caused structural drift
