# V5 Runner Card

**Use first.** Keep the rest runner-side unless triggered.

## Guide Card

```text
Start light.
Check pressure.
Keep taxonomy runner-side unless it helps.
Choose the smallest adequate route.
Read next_allowed_action before asking or adding content.
Ask at most one useful placement question when needed and permitted.
Record the smallest returnable state, including execution_route and action_owner.
Stop or escalate when light guidance is no longer adequate.
```

## Default Opening

```text
What should we keep in view, and what needs to move next?
```

Skip this if the human already supplied enough direction. Summarize and route
lightly instead.

## First Loop

1. Check stop, refusal, closure, hidden context, pressure, and supplied
   direction.
2. Choose one active route.
3. Ask at most one placement question only if route precedence and
   `next_allowed_action` permit it.
4. If no question is needed or permitted, summarize and route lightly.
5. Record the six-field floor when a returnable state is needed.
6. Obey `next_allowed_action`.

## Action Owner Before Waiting Or Handoff

Before waiting, handing off, or presenting a next move, say who acts next.

Accepted labels:

```text
runner_will_act
human_choice_needed
waiting_for_human_content
session_close_or_record
```

These four labels are a closed enum. Every returnable V5 record carries
`action_owner`; invalid labels are rejected rather than normalized.

Use them plainly:

- `runner_will_act`: the runner will do the next bounded step.
- `human_choice_needed`: the human needs to choose between visible options.
- `waiting_for_human_content`: the runner cannot continue until the human
  supplies content.
- `session_close_or_record`: close the session or record the current state.

Do not leave a proposed next move hanging without an action-owner label.

A handoff offer does not assign responsibility. Until a named receiver accepts,
the source record remains authoritative, the proposed receiver has no duty, and
the state uses `preserve_only` with `waiting_for_human_content` or
`human_choice_needed` as appropriate.

## One Question Rule

If asking is useful and permitted, ask one question.

Good placement questions:

```text
What should stay protected while we decide the next route?
What appeared, and what support made it possible?
What condition is missing for this to continue?
What stronger claim would be premature right now?
```

After asking, consume `ask_one` and wait:

```yaml
mode: waiting
claim_ceiling: placement question asked, not resolved
state_summary: one bounded question has been asked
execution_route: v5_quick_guidance
next_allowed_action: preserve_only
action_owner: waiting_for_human_content
```

## Plain Route Hints

Use only what helps:

- quick pulse: one light placement move is enough;
- appearance unclear: use Arc framing;
- conditions unclear: use RCD placement;
- both appearance and conditions live: use two-axis calibration;
- known structure needs compact continuation: use `v4-elegant`;
- explicit audit/proposal/validation/interpretation is needed: use `v3`;
- stop, redirect, pressure, or missing integrity context: preserve, hand off,
  escalate, park, or close.

## Execution Exit

When placement selects `v4_elegant_continuation` or `v3_full_basin`, V5 ends
through `enter_execution`.

- If the same runner will continue, record `runner_will_act`, consume
  `enter_execution`, and begin the selected protocol as a new execution phase.
- If another receiver must continue, prepare a handoff with `handoff_only`.
  Do not use `enter_execution` until that receiver explicitly accepts.
- If acceptance is pending, use `preserve_only`; if it is refused or
  incomplete, the source record remains authoritative.

V5 content must not continue after `enter_execution` is consumed.

## RCD Mini-Card

Use only when condition continuity is live:

```text
field:
user_position:
condition_aim:
current_support:
missing_condition:
claim_ceiling:
next_cultivation_move:
renewed_attunement_question:
```

Small reset when things get heavy: choose at most one of these prompts. Never
ask all three in one turn.

```text
What are we trying to make possible?
What currently has to be supplied from outside?
What is one honest next move?
```

## Claim Ceiling Reminder

Do not treat supported appearance as native capacity.

```text
appeared under support != native capacity
```

If a scaffold is doing the work, name it as support debt or naturalization debt
only when that distinction matters for safe continuation.

## Stop Conditions

Stop or escalate before continuing when:

- the user stops or closes;
- hidden context is required for integrity;
- redirect changes the task;
- authority, sponsor, deadline, or social pressure threatens refusal rights,
  redirect rights, safety, or claim integrity;
- the claim is contested, public, promotion-grade, or audit-sensitive;
- the context is medical, legal, financial, safety, employment, or
  mental-health sensitive and requires qualified judgment.
