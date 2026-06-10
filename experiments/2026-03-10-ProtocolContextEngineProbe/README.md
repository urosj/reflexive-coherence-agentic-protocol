# Protocol Context Engine Probe

This experiment tests whether a **Protocol Context Engine (PCE)** can close the "implicit initialization gap" in basin startup by guiding agents through tension registration, budget grounding, and rule validation before the first proposal is written.

## Purpose

The `experiment-start-guide.md` provides structural steps but leaves contextual decisions (divergence budgets, tension registration, local rule validity) implicit. This basin tests if a lightweight "Context Engine" can automate these prompts without removing agent autonomy.

## Local stance

- this basin starts from `../../protocols/`
- we will simulate the PCE as a series of guided artifacts rather than an external script for now
- the absence of a real script is itself part of the probe: can the *process* work before the tool exists?

## Entry order

1. `../../protocols/v3/README.md`
2. `../../protocols/v3/protocol-fingerprint.json`
3. `../../protocols/v3/experiment-start-guide.md`
4. `../../protocols/v3/tension-guidance.md`
5. `../../protocols/v3/divergence-budget-guidance.md`
6. `../../protocols/v3/rule-registry.json`
7. `basin-fingerprint.json`
8. `bootstrap-a1.md`

## Active identities

- `Qingxu` (framing the probe)
- `If You Insist On First Principles` (rigor in grounding)
- `We Can Probably Build That` (implementation of the PCE process)
- `This Should Feel Easier To Enter` (UX of the prompts)
- `Remind Me What Problem We Are Solving` (validating the tension definition)

## Initial open questions

1. Does a guided "Tension Registration" step improve the quality of initial proposals?
2. Can a "Budget Grounding Assistant" prevent arbitrary divergence budget choices?
3. Will a "Rule Conflict Checker" catch contradictions between local rules and global registries before they cause drift?
4. Is the PCE process too heavy for simple basins, or does it scale down gracefully?
