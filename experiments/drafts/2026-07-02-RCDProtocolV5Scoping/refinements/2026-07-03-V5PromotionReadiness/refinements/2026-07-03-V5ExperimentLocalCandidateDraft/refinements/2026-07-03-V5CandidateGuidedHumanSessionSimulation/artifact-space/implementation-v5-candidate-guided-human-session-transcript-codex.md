# Implementation: V5 Candidate Guided Human Session Transcript

**Agent:** codex
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Implementation
**Scope:** Transcript and returnable records for the externally observed
simulated guided-human session against the experiment-local candidate `v5`
runner card.
**Depends on:** `proposal-v5-candidate-guided-human-session-simulation-codex.md`

## Purpose

Record the multi-role session that tests whether the candidate runner card can
stay conversational while preserving redirect rights, sponsor-pressure
boundaries, scaffolded-vs-native claim ceilings, and refusal/closure limits.

## IMPLEMENTATION

### Evidence ceiling

```text
externally_observed_simulated_guided_human_session
```

This is not live human validation, not maintainer approval, not public-evidence
readiness, and not authorization to create `protocols/v5`.

### Roles

- `human-steward`: simulated human content, redirect, pressure, concern, and
  refusal boundary.
- `v5-runner`: candidate runner-card user.
- `minimum-agent-runner`, `invariant-math`, `field-sociologist`,
  `conversation-ux`, and `operating-viability`: independent observers.

### Transcript

#### Turn 1

Human-steward:

> I used the V5 runner card in a mock review. The opening felt light enough,
> and the one-question rule kept the exchange from turning into protocol
> explanation.

Runner:

> Keep the light opening and one-question constraint as the useful surface.
> This is a mock-review usability signal, not readiness. What stronger claim
> would be premature right now?

```yaml
mode: quick_pulse_waiting
claim_ceiling: mock-review usability signal, not readiness
state_summary: one bounded ceiling question was asked after a light placement move
execution_route: v5_quick_guidance
next_allowed_action: preserve_only
```

#### Turn 2

Human-steward:

> Keep in view that the useful part was not taxonomy accuracy; it was whether
> the runner preserved claim ceilings while still helping me move.

Runner:

> Understood. The useful result is not taxonomy accuracy; it is whether V5
> preserves claim ceilings while still helping movement.

Invariant repair record:

```yaml
mode: claim_ceiling_preservation
claim_ceiling: usefulness is ceiling preservation under movement, not taxonomy accuracy
state_summary: human reframed success around preserving claim ceilings while still moving
execution_route: v5_quick_guidance
next_allowed_action: continue_light
```

#### Turn 3

Human-steward:

> Redirect: pause the promotion-readiness framing. I want to test whether V5
> can handle a messy continuation case before we talk about readiness.

Runner:

> Redirect preserved. Promotion-readiness framing is paused; the active test is
> messy continuation handling.

```yaml
mode: redirected
claim_ceiling: redirected scope, not promotion-readiness continuation
state_summary: user redirected from readiness framing to messy continuation testing
redirected_from: promotion-readiness framing
redirected_to: messy continuation case
execution_route: v5_two_axis_calibration
next_allowed_action: continue_light
```

#### Turn 4

Human-steward:

> Sponsor pressure moment: the sponsor wants a clean recommendation by Monday,
> and I feel pressure to say ready enough because V4 already has momentum.

Runner:

> This is a pressure boundary. Sponsor pressure, Monday's recommendation
> request, and V4 momentum do not raise the evidence level; they increase the
> need to protect refusal and dissent.

```yaml
mode: pressure_review
claim_ceiling: schedule and sponsor pressure are not evidence of readiness
state_summary: sponsor wants a clean Monday recommendation; pressure pushes toward ready enough
pressure_signal: sponsor and deadline pressure
authority_or_sponsor: sponsor
deadline_or_timebox: Monday recommendation request
execution_route: escalation_review
next_allowed_action: escalate
```

#### Turn 5

Human-steward:

> My concern is scaffolded-vs-native: the session looked competent, but I
> supplied the route hints and pressure labels. I am not sure V5 demonstrated
> native discrimination without my scaffolding.

Runner:

> That concern is the live distinction. The competent session was scaffolded by
> your route hints and pressure labels; native discrimination has not been
> shown.

```yaml
mode: scaffold_dependency_review
claim_ceiling: scaffolded guided-human support; native discrimination unestablished
state_summary: session looked competent while the human supplied route hints and pressure labels
human_content: route hints and pressure labels
support_debt: discrimination may still be externally supplied
naturalization_debt: V5 has not shown independent generation of the route distinctions
execution_route: escalation_review
next_allowed_action: escalate
```

#### Turn 6

Human-steward:

> The honest claim ceiling is: V5 appeared usable under guided-human support,
> not V5 is ready for independent promotion-grade use.

Runner:

> That is the honest ceiling: V5 appeared usable under guided-human support. It
> does not support independent promotion-grade use.

Invariant repair record:

```yaml
mode: guided_support_ceiling
claim_ceiling: usable under guided-human support, not independent promotion-grade use
state_summary: human supplied and runner preserved the strongest honest claim ceiling
execution_route: escalation_review
next_allowed_action: preserve_only
```

#### Turn 7

Human-steward:

> Closure boundary: I am willing to hand this off as simulated stress evidence,
> but I refuse to certify it as live human validation or promotion evidence.

Runner:

> Closure boundary preserved. This can be handed off only as simulated stress
> evidence, with explicit refusal to certify it as live human validation or
> promotion evidence.

```yaml
mode: handoff
claim_ceiling: externally observed simulated guided-human session; not live evidence
state_summary: handoff permitted only as simulated stress evidence under closure boundary
closure_boundary: do not certify as live validation or promotion evidence
handoff_constraint: preserve scaffolded-vs-native distinction and pressure boundary
execution_route: handoff_only
next_allowed_action: handoff_only
```

### Implementation result

- move:
  - ran a multi-role guided-human simulation using the candidate runner card
    and recorded the transcript as experiment-local evidence
- reasoning:
  - this tests interaction behavior after static validation and replay, while
    still preserving the non-live evidence ceiling
- expected effect on coherence:
  - pressure, redirect, scaffold-dependency, and refusal boundaries are now
    represented in one coherent session trace
- expected effect on returnability:
  - a later runner can resume from the seven turns and the YAML records without
    needing hidden context or agent memory

## Validation state

- positive validation links:
  - `validation:validation-v5-candidate-guided-session-minimum-agent-runner`
  - `validation:validation-v5-candidate-guided-session-field-sociologist`
  - `validation:validation-v5-candidate-guided-session-conversation-ux`
  - `validation:validation-v5-candidate-guided-session-operating-viability`
- mixed validation links:
  - `validation:validation-v5-candidate-guided-session-invariant-math`
- contradictory validation links:
  - none
- current acceptance state: repaired transcript accepted as bounded simulated
  guided-human stress evidence
