# Implementation: V5 Compact Runtime Contract Findings

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Parent scoping update from the compact runtime prototype findings
**Depends on:** `proposal-v5-lightweight-runner-contract-codex.md`, `interpretation-v5-lightweight-runner-contract-seven-role-synthesis-codex.md`, `../refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-compact-runtime-prototype-essential-findings-for-v5-codex.md`

## Purpose

Record what the completed compact runtime prototype changes in the parent
`RCDProtocolV5Scoping` basin. This artifact incorporates the child basin's
cross-case findings as parent scoping constraints, without treating them as
final `v5` schema, UI, template, deployment proof, or replacement for `v3`/`v4`.

## IMPLEMENTATION

### 1. Implemented parent update

The parent basin now treats the compact runtime prototype as bounded evidence
for a `v5` runner-contract layer.

The accepted parent-level claim is:

```text
The compact runtime is viable as a small runner contract prototype for v5
scoping, but not as final v5 readiness.
```

The child synthesis surface is:

- `../refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-compact-runtime-prototype-essential-findings-for-v5-codex.md`

That child basin completed five scripted execution cases:

- normal iteration;
- redirect;
- hard-stop refusal;
- pressure escalation;
- handoff/re-entry.

Each case was mixed-positive inside a narrow scripted ceiling. The parent basin
should use the stable constraints, not promote the evidence ceiling.

### 2. Runner-contract constraints carried into parent scoping

The parent `v5` scoping basin should preserve these as required runner
constraints:

1. Start with plain-language contact.
2. Check pressure before choosing a light mode.
3. Keep at most one active light mode.
4. Ask one useful question only when the current record permits asking.
5. Preserve wrong-question moments and redirects instead of smoothing them into
   agreement.
6. Treat hard-stop refusal as terminal unless the user explicitly reopens.
7. Escalate before light continuation when pressure threatens
   redirect/refusal rights or claim integrity.
8. Make handoff action-limited before it is content-rich.
9. Use `next_allowed_action` as the central continuation guard.
10. Preserve claim ceilings explicitly.

This turns the parent `v5` candidate away from a heavy template-first protocol
and toward a small conversational runner whose job is to decide how to start,
when to ask, when to stop, when to preserve, and when to escalate.

### 3. Required floors that remain in parent scope

The parent basin should keep these floors as design surfaces:

- quick-run floor for ordinary lightweight progress;
- hard-stop floor for terminal refusal;
- handoff floor for low-context return;
- escalation candidate floor for pressure, contested claims, public evidence,
  hidden context, or excessive synthesis.

These are floors, not full schemas. They should remain minimal until a later
record-floor specification proves that adding fields improves returnability
without recreating `v3`/`v4` weight.

### 4. Conditional supports that must not become quick-run requirements

The compact prototype found several useful supports that should stay
conditional:

- redirect marker;
- validation-only action labels;
- pressure details beyond the triggered pressure check;
- source pointer detail beyond what returnability requires;
- public-facing wording support.

These may appear when triggered by the case, but they should not become
required quick-run fields.

### 5. Mixed-results classification for parent decisions

Essential blockers before parent `v5` design stabilizes a runner contract:

- define allowed `next_allowed_action` values without validation-only names;
- define the pressure check compactly enough for weak runners;
- define refusal terminality and reopening conditions in runner guidance;
- define handoff semantics as action constraints, not broad context recovery;
- keep claim ceilings mandatory when escalating or summarizing.

Important hardening, but not blockers for current parent scoping:

- live multi-party pressure trials;
- independent weak-agent replication;
- public-update wording patterns;
- final UI or template shape;
- final persistence, retention, or operational recipient rules;
- richer source-pointer conventions.

Explicitly out of scope here:

- final `v5` schema;
- production guide;
- replacing `v3` or `v4`;
- evidence that humans will feel safe refusing or redirecting under real
  organizational cost.

### 6. Parent architecture effect

This update sharpens the current parent architecture:

```text
Arc frames unknown/becoming.
RCD places condition, direction, and iteration.
v5 routes entry, guidance, preservation, handoff, and escalation.
v3/v4 execute heavier coherence maintenance when the runner exits light mode.
```

The compact-runtime findings reinforce that `v5` should place and route what
`v3`/`v4` already know how to execute. They do not replace the heavier
execution layers.

### 7. Next design fork

The next parent move should choose one of these bounded design forks:

- compact runner guide;
- small `next_allowed_action` enum;
- minimal record-floor specification;
- live or independent-use prototype.

Recommended next move:

```text
Define the small next_allowed_action enum and transition semantics.
```

Reason:

- every compact case depended on continuation constraints;
- validation-only action labels need cleanup before guide or schema work;
- the enum is smaller than a full record specification;
- it directly addresses the main cross-case mixed result.

Claim ceiling:

```text
parent scoping update only; not final v5 schema, not deployment proof, and not
promotion of v5 over v3/v4.
```

## Validation state

- positive validation links:
  - `proposal-v5-lightweight-runner-contract-codex.md`
  - `interpretation-v5-lightweight-runner-contract-seven-role-synthesis-codex.md`
  - `../refinements/2026-07-02-V5CompactRuntimeContractPrototype/artifact-space/interpretation-compact-runtime-prototype-essential-findings-for-v5-codex.md`
- contradictory validation links:
  - none
- current acceptance state: implemented as bounded parent scoping update; not
  final `v5` readiness
