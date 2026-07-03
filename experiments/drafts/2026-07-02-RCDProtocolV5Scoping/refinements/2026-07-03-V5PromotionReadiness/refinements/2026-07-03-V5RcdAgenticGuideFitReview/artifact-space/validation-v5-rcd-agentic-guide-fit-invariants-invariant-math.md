# Validation: V5 RCD Agentic Guide Fit Invariants

**Agent:** invariant-math
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Invariant-math validation of whether RCD guide functions can be
expressed without breaking `v5` route/action and record-floor constraints.
**Depends on:** `implementation-v5-rcd-agentic-guide-fit-map-codex.md`

## Purpose

Check whether the RCD guide fit requires expanding `v5` into an unstable schema
or whether the guide's essential functions remain expressible through existing
routes, actions, and triggered fields.

## VALIDATION

### What Was Checked

I checked whether adding guide-fit requirements would break:

- exactly one active route;
- closed route enum;
- closed `next_allowed_action` enum;
- four-field global record floor;
- triggered-field discipline;
- `ask_one` consumption;
- no downgrade from `escalate` or `closed`.

### How It Was Checked

The RCD guide's functions were mapped into existing `v5` structures:

- Quick Mode -> `v5_rcd_placement` plus one bounded question or
  `continue_light`;
- Full Cycle Mode -> escalation or later RCD execution, not default `v5`;
- Return Mode -> `state_summary`, `claim_ceiling`, `next_allowed_action`, and
  optional renewed-attunement triggered content;
- scaffolded-vs-native distinction -> claim-ceiling example and route reason;
- support debt -> optional triggered RCD-placement content;
- high-stakes boundary -> escalation or reflective-only boundary example.

### Observed Fit

The fit is invariant-preserving.

No essential RCD guide function requires:

- a new global record field;
- an open route enum;
- an open action enum;
- repeated questioning after `ask_one`;
- making all RCD stage fields mandatory;
- turning the packet into the RCD ledger.

The RCD route mini-card can be runner-side guidance. It does not need to become
the global record floor.

### Observed Risk

The main invariant risk would appear if future promotion text copied the full
RCD ledger into the `v5` first surface. That would violate the accepted
minimal-surface and triggered-field constraints.

The correct invariant-preserving placement is:

```text
runner-side RCD mini-card; triggered examples; no global field expansion
```

### Returnability Result

Returnability is positive.

The four-field floor can carry the result of an RCD-placement move:

```yaml
mode: rcd_placement
claim_ceiling: condition-placement record, not full RCD ledger
state_summary: field, support, missing condition, and next cultivation move are visible
next_allowed_action: continue_light
```

Additional RCD details should remain in `state_summary` or triggered fields
only when they matter for safe continuation.

### Validation Polarity

```text
positive
```

### Verdict

The fit map is accepted from the invariant lens.

The guide's essential functions are expressible inside the current `v5`
runtime constraints. The promotion candidate should explicitly reject full
ledger import as the default first surface.
