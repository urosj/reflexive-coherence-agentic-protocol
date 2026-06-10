# Protocol Hardening

This directory records protocol-hardening pressures as versioned entries.

Use it when:

- the protocol already looks coherent
- but you want to know where it can still create false confidence, bureaucratic drag, or path-dependent closure
- you want a trace of which hardening pressures have already been identified and which remain open

## Format

Each hardening record should have:

- a timestamp in the filename
- a hardening id such as `PH-1`
- a short name

Recommended filename shape:

- `YYYY-MM-DD-PH-N-short-name.md`

## Current records

1. [2026-03-12-PH-1-epistemic-hardening.md](2026-03-12-PH-1-epistemic-hardening.md)
   - first protocol-level hardening record
   - identifies current failure modes and next pressures
2. [2026-03-12-PH-2-returnability-infrastructure.md](2026-03-12-PH-2-returnability-infrastructure.md)
   - records cross-model re-entry as a real protocol success
   - now also records repeated-domain structural portability and the current lower-bound surface needed for it
3. [2026-03-12-PH-3-orthogonal-structural-pressure.md](2026-03-12-PH-3-orthogonal-structural-pressure.md)
   - reframes challenger pressure in native RC terms
   - focuses on structural-axis coverage rather than diversity for its own sake
4. [2026-03-18-PH-4-weak-agent-usability.md](2026-03-18-PH-4-weak-agent-usability.md)
   - records discoverability failures seen in weaker-agent runs
   - focuses on making existing supports visible before adding new machinery
   - now also records the deeper onboarding failure where agents treat the protocol as post-hoc rules instead of in-process infrastructure
   - now also records a bounded guided-success regime:
     - `v0.2` over `v0.1`
     - `protocol_lint v2` as executable repair pressure
     - at most `2` low-B agents actively mutating at once
   - current stop boundary: the next limit is not obviously more `v0.2` tooling but current-agent failure to operationalize structure under delegation without guidance
5. [2026-03-19-PH-5-closure-bias-vs-coherence.md](2026-03-19-PH-5-closure-bias-vs-coherence.md)
   - records a deeper pressure than discoverability: closure-driven local optimization
   - asks whether agents value coherence enough to sustain structure without collapsing into cheap result-first completion
   - now also records that this bias is pressure-sensitive rather than absolute, and can be reduced by stronger prompting, queue discipline, and lint-backed repair

## How to use this

- read the newest hardening record before opening a protocol-hardening basin
- when a pressure is addressed, add the addressing basin or protocol surface back into that record
- do not overwrite earlier records; add new ones when the hardening direction changes materially
