# Validation: V5 RCD Agentic Guide Fit Learning

**Agent:** learning-facilitator
**Date:** 2026-07-03
**Status:** Recorded
**Aspect:** Validation
**Scope:** Learning-facilitator validation of RCD guide fit and first-use
learnability.
**Depends on:** `implementation-v5-rcd-agentic-guide-fit-map-codex.md`

## Purpose

Check whether the fit map preserves the RCD Agentic Guide's learning discipline
while keeping `v5` light enough for first use.

## VALIDATION

### What Was Checked

I checked whether `v5` can support a learner entering RCD-style work without
being forced through the full RCD guide.

Focus:

- conversational contact before ledger;
- one or two useful questions rather than large intake;
- preservation of the user's language;
- clear first action;
- RCD condition logic available when needed;
- no conversion of the RCD guide into a form.

### How It Was Checked

The fit map was compared to the RCD guide's learning patterns:

- Quick Mode;
- Full Cycle Mode;
- Return Mode;
- minimal question sets;
- scaffolded-vs-native recipe;
- artifact-capture correction.

### Observed Fit

The fit is positive.

`v5` preserves the guide's learning discipline because it:

- starts from the guide card, not the taxonomy;
- asks at most one bounded placement question;
- records only the smallest returnable state;
- keeps labels runner-side unless useful;
- routes to RCD placement only when condition continuity is live;
- blocks escalation of a light session into a hidden full guide.

The RCD mini-card carry-forward requirement is the right level of repair. It
lets `v5_rcd_placement` ask RCD-shaped questions without forcing every user
into the complete ledger.

### Observed Risk

The main learner risk is omission, not overload.

If the candidate `v5` runner card does not include a small RCD placement card,
low-context runners may route to `v5_rcd_placement` but fail to preserve the
guide's essential condition questions:

```text
what is the field, what is the desired property, what support is present, what
condition is missing, what claim ceiling holds, and what is the next
cultivation move?
```

That is a surface risk, not an architecture gap.

### Returnability Result

Returnability is positive if the candidate draft carries forward:

- RCD route mini-card;
- renewed-attunement prompt;
- three-question reset for heavy moments.

Without these, returnability remains understandable to existing maintainers
but weaker for low-context runners.

### Validation Polarity

```text
positive_with_carry_forward_requirement
```

### Verdict

The fit map is accepted from the learning-facilitator lens.

`v5` does not need to become the RCD Agentic Guide. It needs to preserve a
small RCD route card so condition-oriented learning remains available when
`v5_rcd_placement` is selected.
