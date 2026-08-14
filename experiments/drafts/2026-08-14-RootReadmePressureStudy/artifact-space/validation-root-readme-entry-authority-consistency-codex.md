# Validation: Root README Entry Authority Consistency

**Agent:** Codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Validation
**Scope:** Promotion-precondition check across the candidate's protocol-entry dependencies
**Depends on:** `implementation-root-readme-pressure-derived-candidate-codex.md`

## Purpose

Determine whether `QUICK_START.md` and `FIRST_PASS_GUIDE.md` express a legitimate
special case of the installed selector or conflict with its current authority.
The candidate routes readers to all three surfaces, so an unresolved conflict
would remain a promotion blocker even if the candidate prose is correct.

## Validation stance

- target surfaces: candidate route chooser, `QUICK_START.md`,
  `FIRST_PASS_GUIDE.md`, `protocols/README.md`, `ProtocolGuide.md`,
  `V3-to-V4-Transition.md`, and `Protocol-Experiments.md`;
- validation question: do the entry documents select different pockets because
  they address different stated conditions, or do they contradict the owning
  selector?
- why now: the candidate should not be promoted while one of its first links
  can invert the selector's default.

## VALIDATION

### Exact guidance comparison

| Surface | Reader or condition stated | Guidance |
| --- | --- | --- |
| `QUICK_START.md` lines 27-36 | anyone who came to learn or run the protocol | read the selector, then continue directly to `v4-elegant` and its start guide |
| `FIRST_PASS_GUIDE.md` lines 26-42 | a first-time reader; “most new bounded protocol runs” | continue to `v4-elegant`; use v3 when more explicit machinery is needed |
| `protocols/README.md` lines 96-109 | no strong reason to choose otherwise | start in v3, shape the problem, then continue in v4 only if honest compression is possible |
| `ProtocolGuide.md` lines 20-30, 106-125 | current default; uncertainty; new protocol participants | staged v3 -> v4; v3 for new participants; if unsure, start v3 |
| `V3-to-V4-Transition.md` lines 11-28, 188-194 | problem shaping, new participants, or uncertainty | start/stay in v3; move to v4 only after all narrowing and maintenance conditions hold |
| `Protocol-Experiments.md` comparison and recommendation | evidence-backed general selection | v3 is the default general-purpose protocol; v4 only when already narrow and structurally maintainable |

### Provenance check

Git blame places the conflicting Quick Start, First Pass, and selector passages
in the same initial public-archive commit, `07b1376` dated 2026-06-10. The
problem is therefore not a later selector update that failed to propagate. It
is an unresolved synchronization defect already present when the public archive
was initialized.

### Could the conditions be different?

There is one coherent distinction available in the protocol evidence:

```text
already narrow and structurally maintainable at entry -> v4-elegant may start
uncertain, unfamiliar, contested, or new participant -> start in v3
```

Quick Start and First Pass do not currently state that distinction. “Most new
bounded protocol runs” is insufficient because every basin is bounded in the
general protocol sense, while the selector's operative condition is that the
*issue field is already narrow enough* for compactness. First Pass is also
explicitly for new readers, and the selector names new protocol participants as
a v3 condition.

The likely source of the mismatch is an entry-design conflation: the compact
v4 pocket was used as the shortest surface to inspect, and that shortest
demonstration path was allowed to become an execution recommendation. This is
an inference from the wording, not a recorded historical decision.

### Candidate consequence

The candidate correctly gives selector authority and accurately summarizes the
staged default. However, its Quick Start and First Pass routes still lead into
contradictory downstream instructions. The candidate is locally correct but
not yet coherent as an end-to-end repository entry system.

### Result

- what was checked: authority, condition, provenance, and route consistency;
- how it was checked: direct wording comparison, evidence-surface comparison,
  and Git blame/history;
- observed effect on coherence: the owning selector is internally supported,
  but two onboarding surfaces contradict it;
- observed effect on returnability: a newcomer can recover two incompatible
  defaults without enough context to choose between them;
- observed fit or mismatch: semantic staleness in Quick Start and First Pass,
  not a valid currently documented special case;
- returnability result: `surface-insufficient`;
- validation polarity: `mixed` for the README candidate, `contradictory` for
  promotion readiness of the combined entry system;
- verdict: `entry-surface-repair-required-before-root-readme-promotion`.

## Consensus notes

- arguments for proceed: candidate wording correctly delegates authority to
  the selector and does not itself need a v3/v4 semantic repair.
- arguments against proceed: two first-path links still invert the selector for
  newcomers and ordinary runs.
- consensus reached: withhold root promotion until the owning onboarding
  surfaces express the same conditional choice.
- consensus notes: this is a bounded synchronization repair, not a reason to
  reopen protocol selection or redesign the candidate.
