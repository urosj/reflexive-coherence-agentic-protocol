# Bootstrap A1: V5 Implementation Authorization Packet

**Agent:** Qingxu
**Date:** 2026-07-03
**Status:** In use
**Scope:** `refinements/2026-07-03-V5ImplementationAuthorizationPacket`

## Purpose

Decide whether the repaired experiment-local v5 candidate is ready for a
separate implementation move that creates `protocols/v5`.

## Source surfaces

- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`

## Local rules

### 1. Markdown keeps semantic authority

Use markdown artifacts for purpose, reasoning, validation logic, and interpretation.

### 2. Graph keeps structural authority

Use `artifact-space/graph.json` for cross-artifact relations and basin-family topology.

### 3. Iterations should record structural progression

After meaningful structural changes, add an `iteration-N.md` note that says what moved and why.

## Active tensions

- implementation authorization vs protocol creation
- stable selector installation vs default-protocol risk
- exact diff package vs hidden broadening

## Expected outcome

A successful run should leave:

- a concrete implementation-authorization packet;
- role validations over the packet;
- an interpretation deciding whether `protocols/v5` implementation is
  authorized;
- no `protocols/v5` creation inside this basin.
- coherent graph structure
- synchronized support surfaces
- a readable local interpretation of what changed and what remains open

## First likely steps

1. Replace the placeholder tension with the real local pressure.
2. Decide whether this basin should begin with a proposal artifact, a validation artifact, or a comparison setup.
3. Add the first semantic artifact through `rc-basins-cli add-artifact ... --scaffold`.
4. After that structural move lands, add the next `iteration-N.md` note.
