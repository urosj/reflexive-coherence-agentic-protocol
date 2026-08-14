# Quick Start

This repository develops **Reflexive Coherence agentic protocols**: basin-based
ways for agents and humans to propose, implement, validate, interpret, and
continue inquiry without losing the structure that makes the work returnable.

## The Short Version

The core loop is:

```text
proposal -> implementation -> validation -> interpretation
```

A basin preserves the work around that loop: artifacts, relations, tensions,
iteration notes, fingerprints, indexes, and evidence. The goal is not ceremony.
The goal is that another participant can later re-enter the work and understand
what was tried, what changed, what held, and what still needs pressure.

## Read First

If you came here to contribute, start with
[CONTRIBUTING.md](CONTRIBUTING.md) and choose the smallest route that fits.
An ordinary correction does not require completing the protocol reading path
or opening a basin.

If you came here to learn or run the protocol, read these in order:

1. [README.md](README.md)
2. [protocols/README.md](protocols/README.md)
3. [protocols/v4-elegant/README.md](protocols/v4-elegant/README.md)
4. [protocols/v4-elegant/experiment-start-guide.md](protocols/v4-elegant/experiment-start-guide.md)
5. [implementation/specifications/rc-basins-cli-v0.3.md](implementation/specifications/rc-basins-cli-v0.3.md)

This path gives the repository map, the protocol selector, the current compact
protocol, the startup path, and the current bounded geometry tooling.

## Try The CLI

No package install is required for the basic local CLI path. From the repository
root:

```sh
python implementation/src/rc_basins_cli.py create-basin /tmp/rc-demo-basin --title "RC Demo Basin"
python implementation/src/rc_basins_cli.py add-artifact /tmp/rc-demo-basin proposal first-continuation --scaffold
python implementation/src/rc_basins_cli.py validate-structure /tmp/rc-demo-basin --validate-all
```

That creates a basin root, a first proposal artifact, a graph registry, a
fingerprint, an artifact index, and validation output.

## Then Choose A Path

For the current reusable protocol:

- [protocols/README.md](protocols/README.md)
- [protocols/v4-elegant/README.md](protocols/v4-elegant/README.md)
- [protocols/v3/README.md](protocols/v3/README.md)

For the current extension draft:

- [experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md](experiments/drafts/2026-07-02-RCDProtocolV5Scoping/README.md)
  `v5` placement/routing/cultivation pocket draft. It is authorized for a later
  `protocols/v5` implementation move, but `protocols/v5` is not installed yet.
  It was bootstrapped through the existing `v3`/`v4-elegant` protocol practice
  and the Arc/RCD background papers, not through an external method.

For protocol hardening:

- [protocols/hardening/README.md](protocols/hardening/README.md)
- [protocols/Protocol-Hardening.md](protocols/Protocol-Hardening.md)
- [protocols/V3-to-V4-Transition.md](protocols/V3-to-V4-Transition.md)

For implementation and validation support:

- [implementation/specifications/rc-basins-cli-v0.1.md](implementation/specifications/rc-basins-cli-v0.1.md)
- [implementation/specifications/rc-basins-cli-v0.2.md](implementation/specifications/rc-basins-cli-v0.2.md)
- [implementation/specifications/rc-basins-cli-v0.3.md](implementation/specifications/rc-basins-cli-v0.3.md)
- [implementation/specifications/protocol-lint-v2.md](implementation/specifications/protocol-lint-v2.md)
- [implementation/src/rc_basins_cli.py](implementation/src/rc_basins_cli.py)
- [implementation/src/protocol_lint.py](implementation/src/protocol_lint.py)

For conceptual grounding:

- [theory/README.md](theory/README.md)
- [theory/2026-02-CoherenceEngineering-v1.md](theory/2026-02-CoherenceEngineering-v1.md)
- [Arc of Becoming README](https://github.com/urosj/geometric-reflexive-coherence/blob/main/arc-of-becoming/README.md)
- [2026-01-LanguageOfBecoming.md](https://github.com/urosj/geometric-reflexive-coherence/blob/main/arc-of-becoming/2026-01-LanguageOfBecoming.md)

For a speculative long-range vision:

- [VISION-Qingxu.md](VISION-Qingxu.md)

## How To Read Claims

Read claims at the strength stated by the artifact:

- `definition` means a proposed formal object or rule;
- `observation` means a pattern recorded from a run or investigation;
- `supported` means supported under the controls described in that artifact;
- `blocked` means a failed path or missing condition;
- `future work` means the construction is not yet implemented or validated.

The repository is an open laboratory. Its value depends on making the reasoning,
artifact relations, failures, and promotions visible enough to inspect, repeat,
criticize, or extend.
