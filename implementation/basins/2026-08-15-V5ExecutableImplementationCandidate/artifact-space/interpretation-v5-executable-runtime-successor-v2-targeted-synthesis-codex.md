# Interpretation: V5 Executable Runtime Successor V2 Targeted Synthesis

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Five-lens targeted revalidation of the frozen successor V2 implementation against the accepted V3 specification
**Depends on:** `validation:validation-v5-executable-runtime-successor-v2-targeted-management-steward`, `validation:validation-v5-executable-runtime-successor-v2-targeted-participation-product-steward`, `validation:validation-v5-executable-runtime-successor-v2-targeted-entry-and-returnability-designer`, `validation:validation-v5-executable-runtime-successor-v2-targeted-protocol-systems-engineer`, `validation:validation-v5-executable-runtime-successor-v2-targeted-research-methodologist`

## Purpose

Consolidate the independent Management, Product, UX, Engineering, and Research
rechecks of the exact successor V2 hashes; separate specification findings from
implementation findings; and define the smallest honest continuation before
integration or promotion can be considered.

## Interpretation

### 1. Converged result

All five lenses return `accept_after_bounded_repair` with mixed polarity. They
agree on the following evidence:

- the accepted V3 specification remains coherent and sufficient for the
  bounded executable record-and-transition kernel under the already recorded
  named-event interpretation;
- no specification reopen is required;
- all frozen predecessor, successor, and V3 hashes checked by the lenses match;
- all 50 successor tests and all 98 repository implementation regression tests
  pass;
- successor V2 closes the first candidate's direct blockers around closed-state
  authority, protected-state release after entry, receiver-label continuity,
  renewed questions, strict JSON, literal non-empty strings, reviewed-contract
  provenance, and inflated event-truth claims;
- successor V2 is nevertheless not a full implementation of its declared
  mechanical scope and is not accepted for stable installation.

This is convergence on a bounded successor repair, not disagreement about the
V5 protocol identity.

### 2. Residuals that survive synthesis

The reports describe five connected repair groups.

#### A. Protected lifecycle ingress and provenance

Authorization now protects a record that is already pending, but flexible
fresh-record events can still manufacture handoff-pending, handoff-accepted,
handoff-completed, or escalation-pending state without consuming the stronger
named lifecycle event. A generic `human_response` can therefore create a
pending handoff or escalation, after which the ordinary protected release path
looks valid even though the checked trace never contained `handoff_offered` or
`escalation_started`.

The next successor must enforce candidate-side lifecycle ingress across every
event branch:

- only `handoff_offered` may introduce a pending handoff or a new
  `handoff_offered_to` value;
- only `escalation_started` may introduce a pending escalation;
- only `receiver_accepted` from a matching pending offer may introduce or
  change `handoff_accepted_by` or complete an accepted handoff;
- refusal/incomplete records must not carry acceptance evidence;
- any retained `handoff_offered_to` on acceptance must match both the prior
  offer and the accepted label;
- records that remain pending handoff or escalation must retain one of the two
  permitted human waiting owners;
- acceptance must carry newly asserted source-authority disposition evidence,
  while still making no claim that the text or real receiver is authentic.

These are transition and record-history invariants. They do not authenticate
events, decide whether a human is authorized, or automate open judgment.

#### B. Truthful state advancement

Exact repeats of the parked hidden-context record under
`hidden_context_detected` and the pressure/escalation record under
`pressure_detected` are accepted with `state_advanced: true`. No record changed,
and the hidden-context case also violates V3's bar on meaningless preservation
re-recording.

The successor should take the smaller, uniform rule: reject a byte-identical
candidate for these events with a deterministic unchanged-record diagnostic,
`state_advanced: false`, retained raw input, and the unchanged last-valid
authority. The transition rules and direct/CLI tests must state this behavior.

#### C. Development-mode claim semantics

Explicit development mode reports `verified: true` when the supplied contract
bytes happen to match the reviewed digest. That conflicts with the successor
specification's claim ceiling and is easy for a downstream caller to misread.

`verified` must mean reviewed conformance verification and therefore be false
whenever development mode is selected. Digest equality may be exposed
separately as `digest_matches_reviewed` without implying conformance. Direct
and CLI tests must cover both canonical and altered contracts in development
mode.

#### D. Contract shape and requirement trace

The machine contract contains all event names, but the claimed
requirement-to-source-to-runtime-to-test trace is coarser than the mechanical
surface. It omits several event/postcondition, protected-ingress, evidence,
terminal, rejection, fixture-parity, and open-judgment families; one local
source anchor is unresolved. The development path also does not require the
full declared nested result-contract shape.

The successor must either validate and trace the declared full contract or
narrow its claims precisely. For this candidate, complete validation and trace
coverage is the more returnable choice: every mechanically enforced family
should resolve to a real normative or explicitly implementation-local source,
a runtime rule, and concrete positive/negative tests.

#### E. Negative-oracle completion

The existing predecessor-side authorization matrices are valuable but do not
cover candidate-side lifecycle construction. Add adversarial sequences for at
least `human_response`, `light_step_completed`, `preserved_state_changed`,
`redirected`, `explicit_reopen`, and relevant escalation releases. Add phase-
contradictory handoff fields, protected waiting-owner changes, exact repeats,
and canonical-development-mode cases. Every rejection test should assert no
advance, retained raw input, unchanged authority, and a deterministic
diagnostic.

### 3. Specification disposition

The V3 specification remains the normative oracle and must not be edited by
this repair. In particular:

- silence and time are not release events;
- `receiver_refused_or_incomplete` remains an explicit caller assertion;
- action selection, named event consumption, and protected waiting are
  distinct stages;
- the runtime validates a caller-asserted event's declared consequences but
  cannot establish that the event occurred or that its human authority is
  genuine.

The residuals arise because successor V2 does not enforce all mechanically
decidable consequences of that model, not because the model is contradictory.

### 4. Candidate and promotion disposition

Successor V2 remains frozen and rejected as the promotion object. Its green
tests establish a strong repair baseline, not acceptance. No copy into
`implementation/src/` or `implementation/specifications/`, no derivation of
`protocols/v5/`, and no repository-facing status update is authorized.

The appropriate continuation is a same-basin `candidate-v3/` derived from the
frozen V2 files. Here “candidate V3” names the third executable candidate; it
does not replace or revise the accepted V3 protocol specification.

### 5. Exact next move

1. Copy the frozen successor V2 into a separately recoverable `candidate-v3/`.
2. Apply only repair groups A–E above to the executable specification, JSON
   contract, runtime, fixtures where necessary, and tests.
3. Rerun source locks, strict JSON, syntax, direct and CLI probes, the expanded
   successor suite, all repository implementation regressions, first- and
   second-candidate freeze checks, and basin structure validation.
4. Record and freeze the exact candidate V3 hashes.
5. Revalidate the frozen candidate through the same five independent lenses,
   with no same-round report reading and explicit checks that V3 remains the
   correct oracle and the full bounded implementation scope is covered.
6. Interpret all five reports before any integration or promotion decision.

## Consolidated validation record

- what was checked:
  - frozen identity, V3 oracle sufficiency, first-candidate repair closure,
    protected authority, lifecycle provenance, owner and receiver continuity,
    rejection containment, strict wire behavior, contract identity and claims,
    traceability, negative coverage, and promotion boundary;
- how it was checked:
  - independent source/contract inspection, exact hashing, 50 successor tests,
    98 repository implementation tests, live CLI and strict-JSON checks,
    exhaustive unauthorized-pair probes, fixture comparison, and adjacent
    adversarial transition sequences;
- observed effect on coherence:
  - the architecture and V3 mapping are coherent, but weaker events can still
    introduce stronger lifecycle stages and exact equality can be mislabeled as
    advancement;
- observed effect on returnability:
  - rejection paths and protected release after entry are strong, but lifecycle
    provenance, phase-consistent evidence, development claims, and trace
    completeness are not yet sufficient for promotion;
- observed fit or mismatch:
  - V3 fits as the oracle; successor V2 is a substantial but incomplete
    implementation of the declared kernel;
- returnability result:
  - `surface-sufficient-after-bounded-repair`;
- validation polarity:
  - five `mixed` validations;
- verdict:
  - `accept_after_bounded_repair`;
- spark recommendation:
  - none; keep the repair in the current implementation basin and preserve the
    complete predecessor lineage.

## What this does not prove

This interpretation does not establish real event truth, human authority,
receiver identity, semantic route correctness, evidence adequacy, persistence,
concurrency safety, deployment readiness, stable API compatibility, empirical
safety, or protocol promotion readiness. Those remain outside this bounded
candidate and require later evidence or separate decisions.
