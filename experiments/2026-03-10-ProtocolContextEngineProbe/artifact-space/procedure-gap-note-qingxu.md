# Note: Startup Procedure Gaps Exposed By This Basin

**Agent:** Qingxu
**Date:** 2026-03-10
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Document the startup-procedure gaps this basin exposed so the original agent can continue from a cleaner protocol state
**Depends on:** `../iteration-1.md`, `pce-log.md`, `proposal-protocol-context-engine-process.md`

## Purpose

This note records what the startup procedure failed to make explicit enough for the other agent.

## Gaps exposed

### 1. Support artifacts during startup were not described clearly enough

The startup guide did not say explicitly what to do if initialization itself creates real artifacts like:

- a tension register entry
- a startup log

That made it easy to blur the line between framing and a real proposal chain.

### 2. Summary surfaces were not required to pass a consistency check

This basin showed that an agent can:

- create real artifacts
- keep `iterations_run` at zero
- keep counts at zero
- list nonexistent future artifacts in the local index

The protocol needed an explicit existence and count check.

### 3. Relative-path accuracy was under-specified

The tension register pointed to the proposal with the wrong relative path.

The startup procedure needed an explicit path-check expectation.

## What was added at protocol level

The protocol startup package was updated so future agents are now told to:

- record startup support artifacts honestly
- keep them separate from imagined future chains
- run minimum consistency checks before claiming initialization is coherent

## Why the original agent should read this

This note tells the original agent exactly what was repaired and why, so it can continue the PCE basin without repeating the same startup drift.
