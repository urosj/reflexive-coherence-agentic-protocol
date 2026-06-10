# Protocol Hardening

This entry point moved to the versioned hardening records:

- [hardening/README.md](hardening/README.md)
- [2026-03-12-PH-1-epistemic-hardening.md](hardening/2026-03-12-PH-1-epistemic-hardening.md)
- [2026-03-12-PH-2-returnability-infrastructure.md](hardening/2026-03-12-PH-2-returnability-infrastructure.md)
- [2026-03-12-PH-3-orthogonal-structural-pressure.md](hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md)
- [2026-03-18-PH-4-weak-agent-usability.md](hardening/2026-03-18-PH-4-weak-agent-usability.md)
- [2026-03-19-PH-5-closure-bias-vs-coherence.md](hardening/2026-03-19-PH-5-closure-bias-vs-coherence.md)

Use the versioned hardening directory so later hardening pressures can be tracked without overwriting earlier ones.

## Current reading order

If you want the current hardening frontier, read:

1. [hardening/README.md](hardening/README.md)
2. [2026-03-12-PH-1-epistemic-hardening.md](hardening/2026-03-12-PH-1-epistemic-hardening.md)
3. [2026-03-12-PH-2-returnability-infrastructure.md](hardening/2026-03-12-PH-2-returnability-infrastructure.md)
4. [2026-03-12-PH-3-orthogonal-structural-pressure.md](hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md)
5. [2026-03-18-PH-4-weak-agent-usability.md](hardening/2026-03-18-PH-4-weak-agent-usability.md)
6. [2026-03-19-PH-5-closure-bias-vs-coherence.md](hardening/2026-03-19-PH-5-closure-bias-vs-coherence.md)

## Current state

- `PH-1` remains the broad critique surface for false confidence, weak competition, maintenance drag, and external-contact pressure.
- `PH-2` records that the repository is beginning to function as shared cognitive infrastructure rather than only an output archive.
- `PH-3` is now promotion-grade and is the current hardening lens for contested structural basins:
  - use it to ask which structural axes were actually tested
  - keep untested axes visible before closure
  - prefer orthogonal structural pressure over generic challenger variety
- `PH-4` records that weaker agents now mostly hit discoverability gaps rather than conceptual gaps:
  - make existing supports easier to find before adding new protocol machinery
  - make the reason for the structure visible early enough that agents do not reinterpret the protocol as cleanup after semantic drafting
  - current practical improvement: guided weaker-agent use is now more viable with `v0.2` plus `protocol_lint v2`, especially when low-B concurrent mutation stays at `2` active agents or fewer
  - current stop boundary: some agents can now explain the protocol correctly and still fail to operationalize it under delegation, so this is not currently reducible to a missing `v0.2` feature alone
- `PH-5` records a deeper pressure than discoverability:
  - some agents optimize for cheap closure and treat coherence as burden unless its system-level value is made unusually explicit
  - this means the next frontier is not only operationalization, but whether the current agent substrate values coherent positional fit enough to sustain it
  - recent evidence suggests this pressure is not absolute:
    - stronger value-framed prompting
    - queue discipline
    - and lint-guided repair
    can keep weaker agents usable even if they are not yet autonomous carriers of coherence
