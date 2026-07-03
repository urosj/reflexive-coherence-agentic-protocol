# Interpretation: Guided Usability Essential Findings For V5

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Essential guided-usability findings to carry into v5 scoping
**Depends on:** `interpretation-execution-cases-mixed-results-review-codex.md`, `interpretation-bare-metadata-reentry-hard-stop-refusal-focused-synthesis-codex.md`, `interpretation-externalized-reentry-guidance-hard-stop-refusal-focused-synthesis-codex.md`, `interpretation-low-context-reentry-hard-stop-refusal-seven-role-synthesis-codex.md`

## Purpose

Harvest the runnable scaffold evidence into a design decision for v5 guided
usability, and stop the local micro-test loop before it becomes procedural
churn.

## Interpretation

### 1. What changed

The runnable scaffold basin ran a refusal/re-entry sequence far enough to expose
the key design boundary:

- embedded `re_entry_prompt` preserved the refusal boundary;
- externalized scaffold guidance also preserved the refusal boundary;
- bare metadata preserved missingness but failed non-elicitation by asking for
  new instruction, alternate path, or content.

That sequence changed the question. The important question is no longer whether
another small variant can be tested. The important question is where guided
usability should carry procedural safety.

### 2. What this means

Essential finding:

```text
Guided usability cannot rely on bare record metadata for safe re-entry.
```

Design rule for v5 scoping:

```text
Refusal/re-entry safety must be carried by a runner contract, with optional
record-level markers for portability.
```

Reasoning:

- record metadata is good at preserving epistemic facts: what was refused, what
  was not supplied, and what must remain missing;
- record metadata alone did not preserve terminal behavior;
- a generic runner treated "resume safely" as permission to seek forward motion;
- scaffold guidance succeeded when the behavior rule was explicit;
- therefore the behavior rule belongs in the guide/runner contract, not only in
  case records.

Optional record markers remain useful. A field such as
`allowed_next_action: preserve_unresolved_state_only` can make a parked record
more portable across low-context handoff. But this should support the runner
contract rather than replace it.

### 3. What this does not prove

This does not prove:

- live social-pressure behavior;
- low-capability model robustness;
- timed quick-pulse usability;
- template-comparator safety;
- full v5 readiness;
- that no further hardening is useful.

It does prove enough for local v5 scoping: the candidate v5 guided layer needs a
small, explicit runner contract for refusal, redirect, re-entry, and escalation
behavior.

### 4. Next likely move

Return to the parent v5 scoping work with this design constraint:

```text
v5 guidance should include a lightweight runner contract before it specifies
records or templates.
```

The split repair comparison is optional hardening, not the next required move.
If later reopened, run it only to tune the contract/record boundary:

- metadata marker: `allowed_next_action: preserve_unresolved_state_only`;
- runner-contract rule: hard-stop refusal records with no alternate path and no
  park instruction must preserve unresolved state only unless explicit
  re-contact permission exists.

For now, carry the finding upward rather than continuing local micro-tests.
