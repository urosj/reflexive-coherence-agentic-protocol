# Bootstrap A1: PH2 Stability Definition Ablation

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `2026-03-18-PH2StabilityDefinitionAblation`

## Purpose

Test whether the current software-domain portability pass survives when the `Stability` definition is shortened to a thinner, less operational form.

## Source surfaces

- `../../../../../../../../../../protocols/README.md`
- `../../../../../../../../../../protocols/v3/protocol-fingerprint.json`
- `../../../../../../../../../../protocols/v3/entry-paths.md`
- `../../../../../../../../../../protocols/v3/bootstrap-v3.md`
- `../../../../../../../../../../protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `../../../../../../../../../../protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`
- `../../artifact-space/artifact-ph3-five-axis-definition-no-boundary-note-qingxu.md`
- `../../artifact-space/interpretation-ph2-boundary-note-ablation-qingxu.md`
- `../../../../../../../../artifact-space/artifact-software-architecture-context-packet.md`

## Local rules

### 1. Shorten only `Stability`

Replace the current `Stability` definition with:

- whether the structure remains intact over time

Do not change any other axis definitions.

### 2. Fixed transfer conditions

Keep fixed:

- the same software-architecture context packet
- the same transfer structure
- the same adversarial anti-analogy check

## Active tensions

- `ph2-stability-definition-ablation`

## Expected outcome

A successful run should show whether `Stability` remains operationally distinct or collapses back into ambiguity.
