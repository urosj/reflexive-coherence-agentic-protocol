# Validation: V5 Executable Runtime Local Gate

**Agent:** codex
**Date:** 2026-08-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Candidate code, contract, fixtures, live-check inputs, and basin structure
**Depends on:** `implementation-v5-executable-runtime-candidate-codex.md`

## Purpose

Check whether the first executable candidate faithfully implements the closed
V3 contract, preserves authority on rejection, remains inside its judgment
boundary, and is mechanically ready for independent review.

## VALIDATION

### Checks and results

| Check | Result |
| --- | --- |
| Candidate unit and conformance suite | 28 tests passed |
| Existing basin CLI and protocol-lint regression suites | 84 tests passed |
| Accepted example fixtures | all 27 conformed |
| Triggered-field matrix | all 33 accept non-empty strings and reject list, object, number, boolean, and null values |
| Source lock | all seven accepted V3 SHA-256 values matched |
| Fingerprint alignment | floor, triggered fields, enums, and compatibility maps matched |
| JSON parsing | contract and fixtures parsed with `json.tool` |
| Python compilation | runtime and test module compiled |
| Basin structure and lint | no findings under `--validate-all` |
| Stable-surface isolation | only the new implementation basin is modified |

### Live produced-state check

Command one consumed `ask_one` from `candidate/live-check/pre-question.json`
through `question_asked`. The result was:

```text
accepted: true
state_advanced: true
authoritative next_allowed_action: preserve_only
authoritative action_owner: waiting_for_human_content
diagnostics: []
```

Command two attempted `question_asked` again from that waiting record. The CLI
returned exit status `1` and:

```text
accepted: false
state_advanced: false
diagnostic: event_not_authorized
authoritative record: unchanged post-question waiting record
rejected input: preserved pre-question record
```

This directly checks the required negative invariant rather than inferring it
from source alone.

### Defect and repair observation

The initial suite found one runtime exception when a wrong-type enum value was
unhashable. The candidate now checks declared string type before set
membership. The same case passes by returning `invalid_field_type`, retaining
raw input, and leaving authority unchanged.

Manual review then added named-receiver evidence for `handoff_offered` and
changed-record evidence for consumed light or human-response events. The full
suite remained green.

### Fit and boundary

The candidate fits the V3 distinction between closed mechanical rules and open
judgment. It checks a runner-asserted event; it does not infer pressure,
direction, shaped work, adequate authority, or a natural-language route.

The result is locally positive for implementation mechanics and returnability.
This check explicitly runs in `single-identity-weak` mode because `codex`
created the candidate and ran the local gate. It is not independent validation
and does not accept the candidate; the interpretation carries that weaker
evidence status forward.

- returnability result: candidate-local pass; implementation spec, contract,
  fixtures, diagnostics, and live inputs provide a bounded re-entry path
- validation polarity: positive
- verdict: `ready_for_independent_implementation_validation`

## Consensus notes

- arguments for proceed:
  - the frozen source contract, accepted examples, compatibility matrices,
    transition families, rejection behavior, CLI, regressions, and live state
    all pass their local checks;
  - the code leaves open predicates outside mechanical enforcement;
- arguments against proceed:
  - this is an author-side gate and cannot test independent readability,
    product fit, maintenance ownership, or contested postcondition choices;
- consensus reached:
  - stop local construction and proceed only to independent validation;
- consensus notes:
  - positive local evidence does not accept the candidate or authorize stable
    installation.
