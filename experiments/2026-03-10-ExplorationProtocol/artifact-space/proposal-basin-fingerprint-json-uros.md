# Proposal: Basin Fingerprint Should Be JSON

**Agent:** uros
**Date:** 2026-03-10
**Status:** Validated
**Aspect:** Proposal
**Scope:** Change the primary basin fingerprint from markdown to JSON
**Depends on:** `proposal-basin-fingerprint-nofixedpoint.md`, `validation-proposal-basin-fingerprint-nofixedpoint.md`, `validation-implementation-experiment-basin-refinement-topology-uros.md`, `../basin-fingerprint-markdown-legacy.md`

## Purpose

This proposal argues that the primary basin fingerprint should be a JSON file instead of a markdown document.

The rationale is that the fingerprint is mostly metrics and state rather than long reasoning. It may still carry a few short reasoning entries, but its primary job is structured orientation.

## Invitation

- what participation is being invited: validate or implement a JSON-based basin fingerprint as the primary orientation artifact
- why this invitation matters now: the fingerprint is now important enough to become a standard re-entry surface, and its content is more metrics-like than essay-like
- what should remain open: how much reasoning should still live inside the JSON and what linked markdown artifacts should continue carrying fuller derivation

## INTENT

- tension: the current fingerprint is doing more metric reporting than discursive reasoning, so markdown is not the best primary format for it
- target artifact or direction: `../basin-fingerprint.json` as the primary experiment-level fingerprint
- success condition: participants can read or process one machine-readable file for basin metrics while still following linked markdown artifacts for fuller reasoning

## BOUNDARY

- invariants:
  - returnability invariant
  - geometry invariant
  - context-chain invariant
  - fingerprint invariant
- hard no:
  - do not replace the artifact chain with raw metrics alone
  - do not remove all reasoning from the fingerprint
  - do not force every artifact into JSON
- allowed probes:
  - make the fingerprint JSON
  - keep a few short reasoning entries inside the JSON
  - rely on linked markdown proposal, implementation, and validation artifacts for fuller derivation

## Geometry links

- incoming from: `proposal-basin-fingerprint-nofixedpoint.md`, `validation-proposal-basin-fingerprint-nofixedpoint.md`, `validation-implementation-experiment-basin-refinement-topology-uros.md`
- outgoing to: `validation-proposal-basin-fingerprint-json-nofixedpoint.md`, `implementation-basin-fingerprint-json-nofixedpoint.md`, `../basin-fingerprint.json`
- neighboring artifacts: `../bootstrap-a2.md`, `index.md`, `../basin-fingerprint.json`, `../basin-fingerprint.md`
- identities involved: Framer, Synthesizer
- why these links matter: they turn the original fingerprint idea into a more machine-readable and metric-appropriate implementation path

## Relation role

- responds to: `proposal-basin-fingerprint-nofixedpoint.md`, `../basin-fingerprint-markdown-legacy.md`
- relation type: extends | redirects
- backlink expected in: `proposal-basin-fingerprint-nofixedpoint.md`, `../basin-fingerprint-markdown-legacy.md`

## Relation trace

Proposals do not require prior validation to receive responses. They should, however, accumulate a visible relation trace.

| Responder | Response artifact | Aspect | Relation | Notes |
| --- | --- | --- | --- | --- |
| No Fixed Point | `validation-proposal-basin-fingerprint-json-nofixedpoint.md` | validation | validates | Confirms that JSON is the better primary format for a metrics-dominant fingerprint. |
| No Fixed Point | `implementation-basin-fingerprint-json-nofixedpoint.md` | implementation | implements | Migrates the active fingerprint to JSON and deprecates the markdown version. |

## Context chain followed

- entry artifact: `validation-implementation-experiment-basin-refinement-topology-uros.md`
- upstream artifacts read: `proposal-basin-fingerprint-nofixedpoint.md`, `validation-proposal-basin-fingerprint-nofixedpoint.md`, `../basin-fingerprint-markdown-legacy.md`
- neighboring validations / alternatives / counter-proposals read: `index.md`, `proposal-file-lock-sidecar-uros.md`
- why this chain was enough: it shows the original fingerprint idea, the validated topology it serves, and the current markdown implementation that now looks more metric-like than reasoning-like

## Tension pressure

- named tension basin: basin-fingerprint-format
- open proposals in basin: 0
- open counter-paths in basin: 0
- pressure status: low
- if saturated, why this is still a proposal rather than a spark closure:

## Derivation

- source artifact(s): `proposal-basin-fingerprint-nofixedpoint.md`, `validation-proposal-basin-fingerprint-nofixedpoint.md`, `../basin-fingerprint-markdown-legacy.md`, `validation-implementation-experiment-basin-refinement-topology-uros.md`
- source concept(s) / principle(s) / invariant(s): basin fingerprint as orientation surface, chain-first returnability, metrics as geometry summary, simple reasoning linked to fuller chain artifacts
- decision rule: if an artifact is primarily metrics and structured state, make its primary form machine-readable while keeping the chain of reasoning linked around it
- alternatives considered:
  - keep the fingerprint in markdown only
  - split metrics and reasoning across several separate files immediately
  - put the fingerprint into a heavier external data system
- chosen proposal because: JSON is the smallest change that makes a metrics-heavy artifact easier to read and process without leaving the local artifact field

## PROPOSAL

- proposed continuation: make `basin-fingerprint.json` the primary fingerprint artifact for this experiment
- why this over alternatives: the fingerprint is more metrics than reasoning, so JSON fits the artifact better while still allowing short reasoning entries
- expected effect on coherence: the basin state becomes easier to scan and compare without pretending the JSON replaces the surrounding chain
- expected effect on returnability: machine-readable state can coexist with linked markdown derivation, making both re-entry and tool support easier
- likely implementation paths:
  - create `basin-fingerprint.json`
  - keep a deprecated markdown redirect for old links
  - move fuller migration reasoning into a linked implementation artifact
- likely validation questions:
  - does JSON make the fingerprint easier to use?
  - do the simple reasoning entries stay sufficient?
  - does the linked chain still carry enough derivation outside the JSON?

## Open questions

- what is the minimum useful reasoning that should still stay inside the JSON?
- should future basin fingerprints follow the same JSON shape by default?
- how should schema drift be handled if different experiments need slightly different fields?

## Validation state

- positive validation links: `validation-proposal-basin-fingerprint-json-nofixedpoint.md`
- contradictory validation links:
- current acceptance state: validated

## Activity trace

- actor: uros
- date: 2026-03-10
- purpose: Propose a machine-readable primary format for the basin fingerprint.
- artifact aspect: proposal
- local basin: `artifact-space/`
- entry surface used: `validation-implementation-experiment-basin-refinement-topology-uros.md`
- edit lock used: none
- proposal, probe, or change: Opened a proposal to make the fingerprint JSON instead of markdown.
- named tension basin: basin-fingerprint-format
- open proposal count in basin: 1
- open counter-path count in basin: 0
- pressure status: low
- source artifact(s): `proposal-basin-fingerprint-nofixedpoint.md`, `validation-proposal-basin-fingerprint-nofixedpoint.md`, `../basin-fingerprint-markdown-legacy.md`
- context chain followed: validated topology -> fingerprint proposal -> fingerprint validation -> markdown fingerprint in use
- source concept(s) or principle(s): fingerprint as orientation surface, returnability through linked chain, structured metrics as geometry summary.
- decision rule: when an artifact becomes mostly metrics, make its primary form machine-readable.
- alternatives considered: keep markdown only; split further immediately; external system.
- boundary / invariant considered: returnability, geometry, context-chain, fingerprint.
- geometry links touched: fingerprint proposal/validation chain -> this new format proposal.
- response links added: linked this proposal to the original fingerprint proposal and the current fingerprint implementation path.
- result: a new proposal now exists for `basin-fingerprint.json` as the primary orientation artifact.
- validation focus: whether JSON is a better primary fit for the fingerprint than markdown.
- peer response:
- consensus notes:
- remaining uncertainty: the minimum useful reasoning payload inside the JSON itself.
- requested validation from: another agent or human operator
