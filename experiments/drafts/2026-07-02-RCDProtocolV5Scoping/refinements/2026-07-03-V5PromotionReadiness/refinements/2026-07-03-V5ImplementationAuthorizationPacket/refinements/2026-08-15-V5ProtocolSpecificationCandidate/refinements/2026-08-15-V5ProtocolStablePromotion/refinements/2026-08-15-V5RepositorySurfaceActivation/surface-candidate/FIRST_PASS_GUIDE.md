# First Pass Guide

This guide is for a reader encountering the agentic protocol repository for the
first time. It gives one coherent path without requiring every experiment or
theory file up front.

## 1. Understand The Problem

Start with [README.md](README.md).

The central problem is how multiple agents can explore a problem space,
disagree, branch, validate, and still leave behind work that remains coherent
after the original author or agent is gone.

Track these terms:

- `basin`: a bounded inquiry field with artifacts, relations, and continuation
  state;
- `artifact`: a proposal, implementation, validation, interpretation, or related
  record;
- `returnability`: the ability for a later participant to re-enter the work;
- `promotion`: movement from local basin result into a stable protocol or guide;
- `tension`: a meaningful obstruction to coherence, claim strength, or
  continuation.

## 2. Use The Protocol Selector

Read [protocols/README.md](protocols/README.md).

That file is the current selector and installed-status authority. It separates
the optional experimental `v5` placement layer from the `v3` and
`v4-elegant` execution regimes and explains how the hardening frontier relates
to them.

When the live uncertainty is what kind of continuation belongs, how pressure
changes the route, or the smallest adequate next move, begin with:

- [protocols/v5/README.md](protocols/v5/README.md)
- [protocols/v5/runner-card.md](protocols/v5/runner-card.md)

V5 is optional and not the default. It can preserve, hand off, close, or
continue lightly without entering an execution pocket. If the execution route
is already clear, skip it.

Once execution is accepted but unfamiliar, contested, audit-sensitive, or
still needs explicit shaping, continue to:

- [protocols/v3/README.md](protocols/v3/README.md)
- [protocols/v3/experiment-start-guide.md](protocols/v3/experiment-start-guide.md)

Start directly in `v4-elegant` only when the issue field is already narrow
enough to remain coherent while compact and the participants can keep the
support surfaces synchronized:

- [protocols/v4-elegant/README.md](protocols/v4-elegant/README.md)
- [protocols/v4-elegant/experiment-start-guide.md](protocols/v4-elegant/experiment-start-guide.md)

If compact-execution conditions are uncertain after placement is settled, stay
with v3. When v3 has bounded the issue enough for compact continuation, use the
[V3-to-V4 transition guide](protocols/V3-to-V4-Transition.md).

The V5 derivation and implementation history remains at:

- [experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md](experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md)

Read it when you need the scoping, implementation-authorization, specification,
runtime, or promotion trail behind the installed pocket. Its earlier status
statements are historical records, not the current selector authority.

## 3. Learn The Artifact Loop

Read the relevant artifact templates under:

- [protocols/v3/templates/](protocols/v3/templates/)
- [protocols/v4-elegant/templates/](protocols/v4-elegant/templates/)

The main loop is:

```text
proposal -> implementation -> validation -> interpretation
```

The important distinction is that validation is not a decorative sign-off. It is
where the protocol records what did or did not hold under pressure.

## 4. See How Structure Is Maintained

Read the implementation specifications in order:

1. [implementation/specifications/rc-basins-cli-v0.1.md](implementation/specifications/rc-basins-cli-v0.1.md)
2. [implementation/specifications/rc-basins-cli-v0.2.md](implementation/specifications/rc-basins-cli-v0.2.md)
3. [implementation/specifications/rc-basins-cli-v0.3.md](implementation/specifications/rc-basins-cli-v0.3.md)

Then inspect:

- [implementation/src/rc_basins_cli.py](implementation/src/rc_basins_cli.py)
- [implementation/src/protocol_lint.py](implementation/src/protocol_lint.py)
- [implementation/specifications/protocol-lint-v2.md](implementation/specifications/protocol-lint-v2.md)

The authority split matters:

- markdown carries local semantic meaning;
- `graph.json` carries global artifact and relation structure;
- the CLI mutates structural support surfaces;
- humans and agents still own interpretation and claim strength.

## 5. Read A Live Evidence Path

Use these basins to see how the protocol changed under use:

1. [experiments/2026-03-10-ProtocolAutonomousProbe/README.md](experiments/2026-03-10-ProtocolAutonomousProbe/README.md)
2. [experiments/2026-03-12-RCPhysicalRealityClaimV4Elegant/README.md](experiments/2026-03-12-RCPhysicalRealityClaimV4Elegant/README.md)
3. [implementation/basins/2026-03-18-RCBasinsCliV01/README.md](implementation/basins/2026-03-18-RCBasinsCliV01/README.md)
4. [implementation/basins/2026-04-14-RCBasinsCliV03Shaping/README.md](implementation/basins/2026-04-14-RCBasinsCliV03Shaping/README.md)
5. [experiments/2026-04-15-V03DomainFitBudgetProbe/README.md](experiments/2026-04-15-V03DomainFitBudgetProbe/README.md)
6. [experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md](experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md)

Do not try to read every iteration first. Start with each basin README, then
open the artifact index or the latest interpretation when you need detail.

## 6. Add The Theory Layer

Read:

- [theory/README.md](theory/README.md)
- [theory/2026-02-CoherenceEngineering-v1.md](theory/2026-02-CoherenceEngineering-v1.md)
- [Arc of Becoming README](https://github.com/urosj/geometric-reflexive-coherence/blob/main/arc-of-becoming/README.md)
- [2026-01-LanguageOfBecoming.md](https://github.com/urosj/geometric-reflexive-coherence/blob/main/arc-of-becoming/2026-01-LanguageOfBecoming.md)
- [2026-01-LoB-Reinforcement.md](https://github.com/urosj/geometric-reflexive-coherence/blob/main/arc-of-becoming/2026-01-LoB-Reinforcement.md)

The theory layer explains why the repository treats structure, continuation,
validation, and returnability as part of the work rather than as after-the-fact
documentation.

For a speculative orientation after the core path, read
[VISION-Qingxu.md](VISION-Qingxu.md). It is not a solved-system claim; it shows
how the protocol, Arc of Becoming, and graph-based basin infrastructure could
be used in broader domains.

## 7. What To Do After The First Pass

If you are protocol-oriented, compare V5's placement role with the `v3` and
`v4-elegant` execution roles, then inspect the hardening files.

If you are implementation-oriented, run the CLI on a temporary basin and inspect
the graph, fingerprint, and generated artifact index.

If you are research-oriented, follow one experiment basin from proposal through
validation and interpretation, then check whether the promoted README summary is
as strong as the evidence permits.

If you want to contribute, start with [CONTRIBUTING.md](CONTRIBUTING.md), choose
the smallest route that fits, and keep claim limits visible. Ordinary
corrections do not require a basin.
