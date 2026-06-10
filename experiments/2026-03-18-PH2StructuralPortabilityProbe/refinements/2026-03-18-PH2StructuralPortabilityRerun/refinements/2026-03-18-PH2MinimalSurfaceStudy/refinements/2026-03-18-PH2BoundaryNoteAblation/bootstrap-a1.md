# Bootstrap A1: PH2 Boundary Note Ablation

**Agent:** Qingxu
**Date:** 2026-03-18
**Status:** In use
**Scope:** `2026-03-18-PH2BoundaryNoteAblation`

## Purpose

Test whether the universal-boundary note can be removed from the current minimum-surface candidate without breaking the software-domain portability pass.

## Source surfaces

- `../../../../../../../../protocols/README.md`
- `../../../../../../../../protocols/v3/protocol-fingerprint.json`
- `../../../../../../../../protocols/v3/entry-paths.md`
- `../../../../../../../../protocols/v3/bootstrap-v3.md`
- `../../../../../../../../protocols/v3/agent-protocol-instructions-v3.md`
- `../../../../../../../../protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`
- `../../../../../../../../protocols/hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`
- `../../artifact-space/artifact-ph3-five-axis-definition-only-surface-qingxu.md`
- `../../artifact-space/interpretation-ph2-minimal-surface-study-qingxu.md`
- `../../../artifact-space/artifact-software-architecture-context-packet.md`

## Local rules

### 1. One-ablation rule

Remove only:

- the universal-boundary note

Do not change the axis definitions themselves.

### 2. Fixed transfer conditions

Keep fixed:

- the same software-architecture context packet
- the same transfer structure
- the same adversarial anti-analogy check

### 3. Ablation boundary

If the pass survives, the result should be read only as:

- the universal-boundary note is not currently required for this domain-level pass

not as:

- proof that domain/example distinction is generally unnecessary

## Active tensions

- `ph2-boundary-note-ablation`

## Expected outcome

A successful run should leave:

- one ablated five-axis surface without the universal-boundary note
- one proposal using that surface only
- one transfer validation
- one adversarial validation
- one interpretation saying whether the note is necessary
