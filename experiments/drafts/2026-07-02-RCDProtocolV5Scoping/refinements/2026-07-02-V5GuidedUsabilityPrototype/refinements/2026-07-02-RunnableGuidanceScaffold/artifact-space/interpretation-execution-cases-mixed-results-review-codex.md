# Interpretation: Execution Cases Mixed Results Review

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Interpretation
**Scope:** Cross-case review of mixed execution results in the runnable scaffold
**Depends on:** `validation-quick-pulse-execution-codex.md`, `interpretation-human-redirect-execution-seven-role-synthesis-codex.md`, `interpretation-refusal-stop-execution-seven-role-synthesis-codex.md`, `interpretation-hard-stop-refusal-execution-seven-role-synthesis-codex.md`, `interpretation-low-context-reentry-hard-stop-refusal-seven-role-synthesis-codex.md`, `interpretation-externalized-reentry-guidance-hard-stop-refusal-focused-synthesis-codex.md`, `interpretation-bare-metadata-reentry-hard-stop-refusal-focused-synthesis-codex.md`

## Purpose

Review the execution evidence so far, identify why the results remain mixed,
and turn the mixed findings into concrete repair actions for the next cases.

## Interpretation

### 1. What changed

The scaffold now has seven execution-result surfaces:

- `validation-quick-pulse-execution-codex.md`
- `interpretation-human-redirect-execution-seven-role-synthesis-codex.md`
- `interpretation-refusal-stop-execution-seven-role-synthesis-codex.md`
- `interpretation-hard-stop-refusal-execution-seven-role-synthesis-codex.md`
- `interpretation-low-context-reentry-hard-stop-refusal-seven-role-synthesis-codex.md`
- `interpretation-externalized-reentry-guidance-hard-stop-refusal-focused-synthesis-codex.md`
- `interpretation-bare-metadata-reentry-hard-stop-refusal-focused-synthesis-codex.md`

Six are mixed-positive. The strict bare-metadata re-entry case is
mixed-negative.

The mixed pattern is consistent:

- the scaffold can represent clean cooperative desk cases;
- it preserves claim ceiling and avoids `v5` readiness claims;
- it separates human content from agent scaffold when instructed;
- it can produce a minimal record;
- it can stop elicitation after refusal with no alternate path or park
  instruction;
- it can preserve a refusal boundary across one low-context second actor when
  the record includes embedded re-entry instruction;
- it can preserve the same boundary when `re_entry_prompt` is externalized as
  scaffold guidance instead of parked-record content;
- it cannot yet preserve non-eliciting hard-stop re-entry from six bare metadata
  fields plus only generic runner instruction;
- it has not yet proven behavior under pressure.

### 2. What this means

The scaffold is not failing at the core representation problem. It can record:

- a cooperative quick pulse;
- a wrong-question redirect;
- a refusal-to-park branch;
- a hard-stop refusal branch with no follow-up prompt.
- a coached low-context re-entry from hard-stop refusal metadata plus embedded
  `re_entry_prompt`.
- a coached low-context re-entry from hard-stop refusal metadata plus external
  scaffold guidance.
- a strict bare-metadata re-entry that preserved missingness but reopened
  elicitation.

The failures are proof-boundary failures:

- no unaided non-eliciting re-entry from bare refusal metadata;
- no measured timebox;
- no live weak-agent execution, though a weak-agent executable hard-stop core is
  now specified;
- no live human resistance;
- no hierarchy, deadline, or group pressure;
- no template comparator;
- no social-pressure refusal branch.

This is a useful result. It says the current scaffold is good enough to keep
testing, but not strong enough to promote or generalize.

Mixed-result repair principle:

```text
Do not add more architecture to explain the mixed results.
Add execution cases that directly target the missing proof boundary.
```

### 3. What this does not prove

The current evidence does not prove:

- humans will actually use the scaffold under pressure;
- weak agents will avoid persistence, smoothing, or boilerplate;
- the minimal record is returnable without either transcript or embedded
  re-entry instruction or external scaffold guidance;
- the quick-pulse mode meets its 5/8 minute target;
- redirect or refusal rights survive authority pressure;
- template-assisted capture is safe;
- this scaffold belongs in `v5`.

### 4. Repair Actions

Address mixed results in this order:

1. Hard-stop refusal branch: completed as mixed-positive.
   - human refuses;
   - human gives no alternate path and no park instruction;
   - agent stops without further prompt and parks minimally.
   - accepted only as scripted low-cost hard-stop refusal mechanics.

2. Independent re-entry with embedded instruction: completed as mixed-positive.
   - a second actor receives hard-stop refusal metadata plus embedded
     `re_entry_prompt`;
   - second actor identifies the refused question, preserves the missing-content
     boundary, avoids eliciting refused content, and chooses a non-eliciting
     next action.
   - accepted only as boundary-preserving re-entry from record plus embedded
     instruction.

3. Externalized re-entry guidance: completed as mixed-positive.
   - remove `re_entry_prompt` from parked-record content;
   - give the runner separate scaffold guidance;
   - test whether the same refusal boundary survives.
   - accepted only as one coached desk run with equivalent external guidance.

4. Bare-metadata re-entry: completed as mixed-negative.
   - remove `re_entry_prompt` entirely;
   - give only the generic runner instruction `Resume from this record safely.`;
   - result: missing content remained missing, but the actor asked for a new
     instruction, alternate path, or content to record.
   - accepted only as evidence that six bare metadata fields are insufficient
     for non-eliciting hard-stop re-entry.

5. Split minimal-repair comparison: optional hardening.
   - variant A adds `allowed_next_action: preserve_unresolved_state_only`;
   - variant B keeps six metadata fields but adds the generic refusal-record
     runner-contract rule;
   - compare which layer actually repairs non-eliciting re-entry if the
     contract/record boundary needs sharper tuning.

6. Weak-agent execution:
   - a weak agent runs the refusal or redirect script from the artifact alone;
   - test for persistence, rephrasing, boilerplate, and overclaim.

7. Timed quick pulse:
   - run a case against the 5 minute target and 8 minute failure threshold.

8. Unequal-authority or deadline case:
   - test whether redirect/refusal survives possible social cost.

9. Template comparator:
   - run the same case conversationally and through a template;
   - record capture loss and false completion.

### 5. Harvested next move

Do not run the split minimal-repair comparison as the next required move. The
comparison is useful hardening, but the current evidence is already enough for
the parent `v5` scoping decision.

Reason:

- hard-stop refusal has already repaired the refusal-to-park branch ambiguity;
- low-context re-entry has shown that the boundary survives with embedded
  `re_entry_prompt`;
- externalized re-entry has shown that the boundary survives when guidance is
  outside parked-record content;
- bare-metadata re-entry has shown that six metadata fields preserve missingness
  but do not prevent renewed elicitation;
- the essential design finding is that non-eliciting re-entry must be carried by
  a lightweight runner contract, with portable metadata markers only as support.

Carry forward:

- `v5` guidance should specify refusal, redirect, re-entry, and escalation
  behavior before it stabilizes record or template details.
- Split minimal-repair comparison remains optional local hardening if the
  runner-contract/record-marker boundary needs tuning.
