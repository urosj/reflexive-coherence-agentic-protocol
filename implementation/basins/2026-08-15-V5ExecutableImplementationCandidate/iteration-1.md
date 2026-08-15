# Iteration 1: Executable boundary and proposal

## Target gap

The accepted V5 specification has no executable record or transition checks.

## Scope boundary

This iteration does not automate route judgment or install stable code.

## Concrete deliverable

The basin scaffold and proposal define a validator/transition-guard candidate
tied to the frozen V3 specification.

## Validation plan

- positive invariant: declared compatible records and transitions pass;
- negative invariant: invalid input does not replace authoritative state;
- live check: inspect CLI output from a valid question transition and an
  invalid repeat attempt.

## Re-entry and write-back

Read `README.md`, then the proposal. All output stays local until independent
validation and a separate promotion decision.

## Outputs

- `README.md`
- `bootstrap-a1.md`
- `basin-fingerprint.json`
- `artifact-space/index.md`
- `artifact-space/graph.json`
- `artifact-space/proposal-v5-executable-runtime-contract-codex.md`
