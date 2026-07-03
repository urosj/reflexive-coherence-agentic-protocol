# Implementation: V5 RCD Agentic Guide Fit Map

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Fit map comparing the RCD Agentic Guide to the experiment-local
`v5` packet, readiness gates, promotion plan, and scaffold self-review.
**Depends on:** `proposal-v5-rcd-agentic-guide-fit-review-codex.md`

## Purpose

Record the comparison as bounded evidence: what fits directly, what differs
legitimately because `v5` is a placement pocket, what must be carried forward
into candidate protocol surfaces, and whether any essential guide capability is
currently inexpressible.

## IMPLEMENTATION

### 1. Compared Surfaces

RCD source:

```text
urosj/geometric-reflexive-coherence:
reflexive-coherence-development/2026-06-ReflexiveCoherenceDevelopment-AgenticGuide.md
```

Portable public reference:

```text
https://github.com/urosj/geometric-reflexive-coherence/blob/main/reflexive-coherence-development/2026-06-ReflexiveCoherenceDevelopment-AgenticGuide.md
```

`v5` experiment surfaces:

- `proposal-v5-experiment-protocol-packet-codex.md`
- `proposal-v5-promotion-readiness-gates-codex.md`
- `proposal-v5-experiment-local-promotion-plan-codex.md`
- `interpretation-v5-scaffold-bootstrapping-self-review-synthesis-consensus-steward.md`

### 2. Fit Summary

The current `v5` architecture fits the RCD Agentic Guide at the level of
protocol discipline, not at the level of identical session shape.

Guide discipline:

- begin with contact, not a form;
- ask fewer, better questions;
- preserve the user's language;
- separate target states from condition aims;
- distinguish signs from functions and scaffolded expression from native
  capacity;
- keep claim ceilings explicit;
- produce one honest next cultivation move;
- return through continuity rather than reset;
- avoid agency substitution, artifact capture, framework imposition, metric
  overclaim, and high-stakes overreach.

`v5` expression:

- guide-card-first entry;
- taxonomy runner-side by default;
- at most one bounded placement question;
- route before execution;
- four-field returnable record floor;
- `next_allowed_action` as a stop/continuation invariant;
- triggered fields for route, source role, pressure, boundary, refusal,
  redirect, handoff, and closure;
- promotion gates that block public or live-use overclaim.

Result:

```text
guide-compatible at placement-pocket level; not a full RCD guide replacement
```

### 3. Direct Fits

| RCD Agentic Guide function | Current `v5` fit |
| --- | --- |
| Contact before closure | Guide-card-first entry and "start light" preserve contact before taxonomy. |
| Ask fewer, better questions | `ask_one` and the timing rule prevent question cascades. |
| Preserve user language | Runner-side taxonomy and plain options support ordinary-language entry. |
| Claim ceilings before confidence | Global `claim_ceiling` field and promotion gates make claim ceilings structural. |
| One next cultivation move | Smallest adequate route and returnable state match the guide's practical next-move discipline. |
| Avoid full ledger before contact | Record only visible, volunteered, or necessary state; do not ask the human to fill fields. |
| Return before reset | `state_summary`, `next_allowed_action`, handoff, parking, and closure preserve re-entry state. |
| Hidden-support and pressure awareness | Triggered pressure/source-role fields and escalation routes support this. |
| Avoid artifact capture | Repetition guard and promotion gates block endless form completion as evidence. |
| Do not treat session success as development proof | Promotion plan explicitly separates simulated/role-reviewed evidence from live or external evidence. |

### 4. Expressible Differences

These are differences, not gaps.

| Difference | Why it is acceptable |
| --- | --- |
| RCD guide has Quick, Full Cycle, and Return modes; `v5` has routes and `next_allowed_action`. | `v5` is a placement pocket. It can route into RCD-style placement without becoming the RCD guide itself. |
| RCD guide has a full development ledger; `v5` has a four-field floor plus triggered fields. | The floor keeps `v5` light and can trigger RCD fields only when `v5_rcd_placement` or two-axis work requires them. |
| RCD guide names stages 0-6; `v5` names attention axes and execution routes. | Stage depth belongs to RCD execution. `v5` only needs to decide whether RCD condition work is the right next pocket. |
| RCD guide speaks in cultivation language; `v5` also handles refusal, redirect, handoff, parking, and closure. | `v5` has a wider placement responsibility because it must decide when not to continue. |
| RCD guide is a facilitator prompt; `v5` is a protocol selector/runner contract. | The architectural level is different; fit should be judged by expressibility and guardrails, not identical wording. |

### 5. Carry-Forward Requirements

These are not gaps, because `v5` can express them. They should be made more
explicit before a candidate `protocols/v5` draft is created.

1. RCD route mini-card

   `v5_rcd_placement` should expose a small runner-side card:

   ```text
   field / position / condition aim / current support / missing condition /
   claim ceiling / next cultivation move / renewed attunement question
   ```

   This preserves the guide's Quick and Return modes without importing the
   full RCD ledger.

2. Scaffolded-vs-native evidence

   Candidate `route-action-table.md` or `boundary-examples.md` should include
   the distinction:

   ```text
   appeared under support != native capacity
   ```

   This can be handled as a triggered measurement/claim-ceiling example, not a
   global field.

3. Support debt and naturalization debt

   These should be available as triggered RCD-placement terms when the session
   involves developmental capacity, agentic systems, teams, or scaffolded
   human-content creation.

4. High-stakes boundary language

   `boundary-examples.md` should include the guide's medical, legal,
   financial, safety, employment, and mental-health boundary posture:

   ```text
   reflective support only; recommend appropriate qualified support where needed
   ```

5. Facilitation dependency

   Candidate guidance should explicitly warn that the agent or guide may become
   a scaffold that creates dependency. This is expressible through support-debt
   and withdrawal/variation examples.

6. Artifact-capture reset

   The runner card should preserve a three-question reset for heavy moments:

   ```text
   What are we trying to make possible?
   What currently has to be supplied from outside?
   What is one honest next move?
   ```

7. Preserve user language

   Candidate first-use text should explicitly state that labels remain
   runner-side unless they help the human redirect. This is already present in
   the packet but should survive promotion editing.

### 6. Actual Gap Check

No current essential guide function appears inexpressible by `v5`.

The closest pressure point is not expressibility but surface readiness:

```text
v5 can express the guide's essential RCD discipline, but the future candidate
protocol files must make the RCD-placement mini-card and scaffolded-vs-native
claim examples explicit enough for low-context use.
```

This is a promotion carry-forward requirement, not a protocol-shape gap.

### 7. Success Evidence

The comparison supports success evidence in two ways.

First, the historical RCD Agentic Guide already proved useful as an agentic
scaffold in prior work: it supported iterative content formation without
forcing closure too early.

Second, the emerging `v5` work followed the same discipline:

- started with guided usability rather than final protocol claims;
- separated quick guidance from basin/audit escalation;
- preserved refusal, redirect, hard-stop, handoff, and hidden-context behavior;
- repaired based on replay and role-lens evidence;
- stopped detail hardening when it no longer changed gates, runner contract, or
  evidence map;
- kept public and promotion claims bounded.

This is success evidence for the `v5` architecture's compatibility with RCD
practice.

It is not live-use proof.

### 8. Remaining Proof Limits

This fit map does not satisfy promotion gates requiring:

- selector-to-runner-card replay;
- first-session learner trace from candidate files;
- live or externally observed guided-human evidence;
- high-stakes and pressure replay;
- human or maintainer review;
- public-facing wording review;
- exact `protocols/v5` candidate draft files.

### 9. Evidence Classification

```text
evidence_type: comparative_design_fit
strength: useful_but_not_promotional
gap_result: no_inexpressible_essential_gap_found
carry_forward: rcd_route_mini_card_and_claim_examples
promotion_effect: strengthens draftability case, not promotion readiness
```

## Validation state

- positive validation links:
  - `validation-v5-rcd-agentic-guide-fit-learning-learning-facilitator.md`
  - `validation-v5-rcd-agentic-guide-fit-invariants-invariant-math.md`
  - `validation-v5-rcd-agentic-guide-fit-social-boundaries-field-sociologist.md`
  - `validation-v5-rcd-agentic-guide-fit-operability-operating-viability.md`
  - `interpretation-v5-rcd-agentic-guide-fit-self-evaluation-synthesis-consensus-steward.md`
- contradictory validation links:
- current acceptance state: accepted as comparison map; not promotion evidence
  by itself
