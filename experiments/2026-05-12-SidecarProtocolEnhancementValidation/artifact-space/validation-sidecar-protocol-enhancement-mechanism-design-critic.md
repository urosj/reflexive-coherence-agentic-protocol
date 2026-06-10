# Validation: Sidecar Protocol Enhancement

**Agent:** Mechanism Design Critic
**Date:** 2026-05-12
**Status:** Recorded
**Aspect:** Validation
**Scope:** Validate whether the sidecar keeps budgets, artifact weights, and event replay out of rank, reward, vote, popularity, or scoreboard semantics.
**Depends on:** `proposal-sidecar-protocol-enhancement-validation-qingxu.md`

## Purpose

This validation checks the main mechanism-design failure mode for sidecar replay: whether a returnability surface that quotes budgets, weights, event order, and branch roles starts to behave like a scoreboard.

This matters because the source basin already identified prestige, currency, and ranking drift as the live risk for `v0.3` budget geometry. A sidecar is protocol-enhancing only if it makes that risk easier to see and resist, not if it turns the risk into a more polished summary table.

## VALIDATION

- what was checked:
  - `artifact-sidecar-domain-fit-budget-probe-returnability.md`
  - `artifact-sidecar-prototype-lint-output.md`
  - the proposal's requested anti-ranking acceptance criterion
  - the target basin's README, root proposal, root synthesis, `show-budget` surface, and prior mechanism-design / incentive validations
  - whether sidecar mentions of `3 / 3 / 2`, artifact weights, event order, and branch roles imply rank, reward, vote, popularity, priority, truth, or consensus
- how it was checked:
  - compared sidecar wording against the target basin's own anti-scoreboard boundary
  - checked whether each budget or weight cue is paired with an authority or diagnostic limitation
  - checked whether the sidecar claims replacement authority over `graph.json`, `show-budget`, artifact weights, or interpretation artifacts
  - checked whether branch labels imply winners/losers or only describe the recorded inquiry path
  - treated the linter result as shape evidence only, not as semantic proof
- observed effect on coherence:
  - mixed-positive
  - positive:
    - the sidecar has an explicit authority legend that makes budget and weight traces diagnostic only, not rank, merit, truth, consensus, reward, or priority
    - the sidecar repeatedly subordinates itself to source artifacts, `graph.json`, `show-budget`, artifact weights, and interpretation artifacts
    - event authority notes block the most dangerous comparative readings: theory does not become the winner, negotiation is not inferior because it has lower budget, and root synthesis is not a universal proof
    - Event E08 directly carries forward the source basin's stop condition against widening-by-inertia and scoreboard drift
  - caution:
    - exact ordinal phrases such as "second-highest", "highest-weight", and "third-highest" are mechanism-sensitive; they are acceptable here because the sidecar frames them as read-order and diagnostic signals, but they would be unsafe if copied into promotion, merit, or priority language
- observed effect on returnability:
  - improved
  - the sidecar makes the source basin's budget path easier to re-enter without requiring a reader to reconstruct why `3 / 3 / 2` matters and why it is not a final ordering
  - the replay preserves the distinction between current allocation, semantic verdict, operator navigation value, and misuse boundary
  - it correctly says `show-budget` wins for current allocation; the sidecar only explains the activity path and blocked misreadings
- observed fit or mismatch:
  - fit:
    - the sidecar avoids rank/reward/vote/popularity drift locally
    - branch budgets remain committed-exploration traces, not domain worth or agent reward
    - artifact weights remain basin-local reading guidance, not authority, consensus, or quality scores
    - event order remains causal replay order, not a race, leaderboard, or staged vote
    - the linter's `No findings` result is interpreted narrowly, which avoids overclaiming tool certainty
  - mismatch / risk:
    - the linter result does not prove semantic safety and should not be cited as acceptance by itself
    - ordinal weight language can normalize scoreboard reading if future sidecars omit the current anti-ranking clauses
    - "highest-budget basins became the obvious first targets" is useful operator navigation language, but should remain navigation-only and not become priority or importance language
    - repeated sidecars could create a de facto dashboard if they are aggregated without preserving source authority and anti-scoreboard notes
- returnability result: improved
- validation polarity: mixed
- verdict:
  - support locally with anti-scoreboard caution
  - this sidecar passes the mechanism-design check as an optional, read-only replay surface because it actively blocks rank, reward, vote, popularity, and scoreboard readings
  - it should not be promoted as a dashboard, routing layer, priority system, or replacement for `show-budget`, `graph.json`, artifact weights, source interpretations, or live validation

## Recommendation

Accept this sidecar as locally protocol-enhancing for returnability, but keep the acceptance narrow.

Future scaffold or lint rules should preserve these requirements:

- every budget or weight mention must be paired with diagnostic-only language
- ordinal phrases such as "highest-weight" should be allowed only when framed as read-order guidance, not quality, priority, popularity, or authority
- sidecar event order must be named as replay order, not vote sequence, rank order, or reward history
- linter success must remain structural evidence only until semantic validators record acceptance
- any aggregated sidecar view must display source authority and anti-scoreboard boundaries beside the replay, not hide them behind a summary surface
