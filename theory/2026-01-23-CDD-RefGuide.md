# Coherence-Driven Development Reference Guide
## Complete Standard for Versions v1–v3

---

## Overview: The Three Versions and Their Relationship

CDD isn't three separate systems—it's one way of thinking that unfolds through three phases of maturity. Each version contains the previous ones; it doesn't replace them.

| Version | Core Purpose | Center of Gravity | When to Use |
|---------|-------------|-------------------|-------------|
| **CDD v1** | Viability (don't die) | Safety controller: minimize failure, restore returnability | Overwhelmed, collapsing, fog navigation needed |
| **CDD v2** | Cultivation (grow basins) | Life support: maximize aliveness, enable ecological coordination | Stable but isolated, multi-basin situations, resonance seeking |
| **CDD v3** | Transmissibility (let go) | Legacy as ecology: make patterns legible and adoptable by strangers | Ready to contribute to shared substrate of thought |

### The Formal Relationship

- **v1 = Core Profile**: Required conformance baseline
- **v2 = Extended Profile**: Superset of v1; adds diagnostics, regime awareness, resonance tracking
- v2 implementations MUST implement v1 core
- v2 MAY omit extended diagnostics if unavailable but MUST then fall back to v1 routing rules

---

# CDD v1 — The Survival Protocol

> *"Don't collapse without a fence."*

## Purpose and Philosophy

CDD v1 answers one foundational question: **How do I make sure I don't destroy my own ability to return to clarity?**

It doesn't solve big problems—it prevents small ones from becoming catastrophes. Its goal is singular: maintain *returnability*—the ability to quickly and safely re-enter a coherent state after any disruption.

Think of it as fog navigation: you have no map, but one wrong turn will take you somewhere you can't find your way back from. v1 gives you three essential tools:
- **Compass (read-out)**: Measure where you are
- **Rope (interface)**: Anchor yourself so you don't slip
- **Logbook (ledger)**: Retrace steps when visibility clears

## Core Templates

### 1. INTENT — Name the tension you're facing

```plaintext
INTENT
goal:   What I'm trying to accomplish
why:    Why it matters—to me, to the project
scope:  What's in bounds and out of bounds
dependencies:  What I need (time, clarity, permission)
time_horizon:  Short-term outcome, long-term practice
```

**When to use**: Starting any project, naming a tension you can't yet explain.

---

### 2. UNCERTAINTY (READOUT) — Measure what you don't know

```plaintext
UNCERTAINTY
unknown:   What specifically do I not understand?
confidence: How sure am I? (be honest—low is fine)
probe:     Bounded experiment to raise understanding (15–30 min)
risk_if_wrong: What's the cost if my probe leads me astray?
```

**When to use**: Feeling stuck but don't know why; acting on assumptions you haven't tested.

---

### 3. BOUNDARY — Set your fence

```plaintext
BOUNDARY
hard_no:   What absolutely cannot happen (no exceptions)
soft_no:   What I generally avoid but might do if conditions met
allowed_probes:  What experiments I'm permitted while in this state
safe_channel:   Where I do the work—notebook, doc, space
repair_clause:   How to recover if something goes wrong
```

**When to use**: Before any irreversible change; defining what can and cannot change.

---

### 4. COMMIT — Make an irreversible promise

```plaintext
COMMIT
promise:   What I'm committing to do
deadline:   When I'll complete it (be realistic)
success_criteria: How I'll know I succeeded—specific, measurable
fallback:   What I do if commit fails or is incomplete
cost:       What I'm investing—time, energy, attention
```

**When to use**: After raising EI* through probe; when boundaries protect invariants.

---

### 5. CONFLICT_TENSION — Handle clashing ideas

```plaintext
CONFLICT
tension:   What's specifically clashing?
stakeholders: Who is affected (you, others)?
constraints_involved: What boundaries does this touch?
proposed_resolution_set:
  1. Option A description
  2. Option B description
probe_to_choose: Run bounded test to pick clearer option
```

**When to use**: Overlap or contradiction between parts of your system; incompatible views in collaboration.

---

## The CDD v1 Cycle (Six Steps)

| Step | Question | Action |
|------|----------|--------|
| 1. Name tension | What's bothering me? | Write one-sentence INTEN­T naming the gap |
| 2. Measure uncertainty | What don't I know? | Run bounded UNCERTAINTY probe |
| 3. Route | Which tension first? | Pick priority, park others for later |
| 4. Set boundary | What can't change? | Write BOUNDARY with hard/soft nos and safe channel |
| 5. Commit & collapse | What do I promise? | Make irreversible change if returnability ↑; log in ledger |
| 6. Reopen | What's next? | Check parked items through new fence |

## Anti-Failure Guards (v1)

These are reflexes, not rules—train them until automatic:

| Guard | Trigger | Reflex Action |
|-------|---------|---------------|
| **Haste** | "I need to ship now" + low reserves | → Stop. Raise reserves first (sleep, scope cut). Then probe. |
| **Doom** | "This will fail" narrative without data | → Replace with bounded probe: "What's smallest test that could prove me wrong?" |
| **Drift** | "How did we get here?" + no record | → Every change must leave trace. Add to ledger immediately. |

## Quick Reference Card (v1)

```
┌─────────────────────────────────────────────────────┐
│ CDD v1 QUICK REFERENCE                               │
├─────────────────────────────────────────────────────┤
│ 1. INTENT      → Name tension (one sentence)        │
│ 2. UNCERTAINTY → Unknown + confidence + probe       │
│ 3. ROUTE       → Pick one, park others              │
│ 4. BOUNDARY    → Hard no / soft no / safe channel   │
│ 5. COMMIT      → Promise + criteria + fallback      │
│ 6. REOPEN      → Check parked through new fence     │
├─────────────────────────────────────────────────────┤
│ GUARDS: Haste → Pause & raise reserves              │
│          Doom → Replace narrative with probe        │
│          Drift→ Log every change                    │
└─────────────────────────────────────────────────────┘
```

---

# CDD v2 — The Cultivation Protocol

> *"Grow basins, not just fix cliffs."*

## Purpose and Philosophy

CDD v2 answers a new question: **How do I make coherence grow—not just stay safe?**

This isn't about avoiding death—it's about becoming part of an ecology where ideas don't just live in your head but can be shared, recognized, reused, and combined with others' ideas. It's **coherence symbiosis**: multiple basins that coexist without forcing each other into one shape.

The shift from v1 to v2 is orientation change:

| Old (v1) | New (v2) |
|----------|----------|
| Fix tension when dangerous | Deepen flow so tensions resolve naturally |
| Single person navigating fog | Shared ecosystem where others contribute |
| One basin you defend | Many compatible basins that connect without merging |
| "Make it safe" | "Make it fertile" |
| Control through boundaries | Let coherence emerge by inviting |

## New Dimensions in v2

### 1. Regimes — Diagnose your state before acting

Your mind isn't just "tense" or "calm"—it's in one of five coherent regimes:

| Regime | Feel | Action |
|--------|------|--------|
| **Deep basin** | Stable, confident, easy to return | Reinforce flow; play; experiment |
| **Shallow basin** | Fragile—one bump knocks you out | Add reserves; strengthen fences first |
| **Fragmented** | Multiple ideas don't talk | Create bridges; find common ground |
| **Leaky** | No clear border—what belongs? | Fix fence; define membership |
| **Bifurcation point** | Fork—two paths possible | Probe gently; don't force choice |

---

### 2. Resonance — Recognition at the level of being

Resonance isn't persuasion or agreement. It's recognition: "this feels like what I've been trying to say all along." When it happens:

- Notice it (not just with people, but with ideas)
- Reinforce it—add examples, publish pattern, make it easier for others to find

---

### 3. Abundance — Precondition for creativity

Abundance isn't luxury—it's fuel for creation. When you have more than enough:
- Experiment without needing results
- Write wild ideas that might not work
- Let your mind wander freely

New basins are born from freedom, not crisis.

## Expanded Template Toolkit (v2)

### 1. INTENT — Invite coherence (not command it)

Same structure as v1, but with cultivation intent: create space where understanding can grow, don't force outcomes.

---

### 2. READOUT — Measure without fixing

Same structure as v1 UNCERTAINTY.

---

### 3. BOUNDARY_INTERFACE — Public fence

Same structure as v1 BOUNDARY, now shared so others know what they can and cannot modify.

---

### 4. COMMITMENT — Embedded in richer context

Same structure as v1 COMMIT.

---

### 5. CONFLICT_TENSION — First-class tension handling

Same structure as v1.

---

### 6. RESONANCE_REINFORCE — Strengthen patterns that aligned

```plaintext
RESONANCE_REINFORCE
what_aligned:   What felt right without being forced?
why_it_resonated: Core quality that made it feel familiar
reinforcement_action:
  - Add example to make pattern clearer
  - Publish where others might encounter it
  - Note what caused resonance for reproduction
```

**When to use**: When something clicks into place; when someone says "this is exactly how I think."

---

### 7. AMPLIFICATION_CHECK — Insight or trauma?

```plaintext
AMPLIFICATION_CHECK
current_state:   What regime are you in?
acceleration:    How fast are things moving?
check_returnability:
  - Can we still explain what we're doing?
  - Can we return to previous states if needed?
  - Are options expanding or shrinking?
verdict:         Insight (keep going) → Trauma (brake & probe)
```

**When to use**: When energy builds and pace quickens; when excitement might mask chaos.

---

## The CDD v2 Cycle

You still use all six v1 steps, but add three cultivation practices:

| Step | Question | Action |
|------|----------|--------|
| 7. Check regime | What state am I in? | Deep / Shallow / Fragmented / Leaky / Bifurcation |
| 8. Reinforce flow | What works well? | Turn into template, add examples, make reusable |
| 9. Amplification check | Insight or trauma? | Returnability ↑ = insight; fragmentation ↑ = brake |

## Anti-Failure Guards (v2)

New failure modes in cultivation mode:

| Guard | Trigger | Reflex Action |
|-------|---------|---------------|
| **Forced Resonance** | "Everyone agrees" but tension underneath | → Run readout: *What's unresolved beneath agreement?* |
| **Template Addiction** | Building more templates than doing work | → Pause—templates are tools, not goals |
| **Abundance Waste** | "I have time" becomes "try everything" | → Focused experimentation, not scattered exploration |
| **Fragmentation Masking** | Multiple basins feel like richness but disconnect | → Ask: *Can I combine these?* Name as CONFLICT if not. |

## Quick Reference Card (v2)

```
┌─────────────────────────────────────────────────────┐
│ CDD v2 QUICK REFERENCE                               │
├─────────────────────────────────────────────────────┤
│ CORE (from v1):                                      │
│   INTENT → UNCERTAINTY → ROUTE → BOUNDARY           │
│   → COMMIT → REOPEN                                 │
│                                                   │
│ NEW (v2 additions):                                  │
│   7. Check regime                                    │
│   8. Reinforce flow                                  │
│   9. Amplification check                             │
│                                                  │
│ REGIMES: Deep / Shallow / Fragmented / Leaky / Fork │
│ RESONANCE: Notice → Reinforce                        │
│ ABUNDANCE: Experiment freely                         │
├─────────────────────────────────────────────────────┤
│ GUARDS: Forced Resonance → Probe unresolved         │
│          Template Addiction → Do work not tools     │
│          Abundance Waste → Focused exploration       │
│          Fragmentation Masking → Name as conflict   │
└─────────────────────────────────────────────────────┘
```

---

# CDD v3 — The Transmissibility Protocol

> *"Make basins legible and adoptable as cultural infrastructure."*

## Purpose and Philosophy

CDD v3 answers: **How do I make my basin so legible, safe, and resonant that others can adopt it—even without knowing me?**

This isn't sharing knowledge—it's building **cultural infrastructure for thought**. Your templates become public paths; your patterns become shared geometry; your way of thinking becomes a seed that others plant in their own soil.

You become not a teacher but a **seed**.

The shift from v2 to v3:

| Old (v2) | New (v3) |
|----------|----------|
| Cultivate your own ecology | Contribute to *shared* ecology of thought |
| Templates are personal tools | Templates are public artifacts for strangers |
| "This works for me" validation | "Anyone can use if they recognize it" standard |
| Feedback private | Resonance traceable and public |
| Leadership = control | Stewardship = letting go |

## New Entities in v3

### 1. Basin Artifact (B\*) — Public, versioned pattern

A basin artifact isn't a document—it's a **pattern of coherence** designed for reuse by strangers who never met you.

Structure:

```plaintext
Name: [Template name]
Version: [Date and version, e.g., v2.1 — 2025-06-14]

Purpose: Why this exists; what problem it solves for others.
Intended contexts: Who might use this?
Invariants: What must never change (core structure).
Allowed variations: How people can adapt without breaking essence.

Safe adaptation clause:
"You may rename terms. You may add examples. Just preserve the structure."

Re-entry notes:
"If this doesn't fit, start from scratch—you're not broken."

What must be ledgered (\mathcal L):
Any changes should go in user's collapse ledger with ΔR and ΔF noted.

Known failure modes:
Common misuse patterns to avoid.

Coherence signatures expected (\Sigma):
  - Low-Friction
  - Resonant
  - Non-Imposing
  - Memory-Stable

---
"Use if it resonates. Fork and adapt freely. No attribution required."
```

---

### 2. Coherence Signature (Σ) — Felt qualities, not ratings

When someone uses your artifact, they report how it *felt*—not opinion, but recognition:

| Core Signatures | Meaning |
|-----------------|---------|
| `Low-Friction` | Easy to adopt; no overhead; feels familiar |
| `Resonant` | Matches my tension; feels right without being told |
| `Non-Imposing` | Doesn't force alignment; lets me adapt |
| `Memory-Stable` | Return later and still understand it |

| Warning Signatures | Meaning |
|---------------------|---------|
| `Rigid` | Too constraining; forced me into wrong shape |
| `Leaky` | No clear border; couldn't tell what belonged |
| `Fragmenting` | Used it and got disconnected pieces instead of coherence |

Signature Report format:

```plaintext
Artifact: [Name + version]
Context used in: Where/how I used this

Felt signature:
  - Low-Friction ✅/❌ (description)
  - Resonant ✅/❌ (description)
  - Non-Imposing ✅/❌ (description)
  - Memory-Stable ✅/❌ (description)

One change I made:
  [What adaptation, if any]

Did it increase returnability?
  Yes/No + explanation
```

---

### 3. Ripple Ledger (RL) — Traceable growth

Public log of how patterns spread—not metrics but history:

```plaintext
Ripple ID: RL-XXX
Source: [Original artifact name]
Event: FORK / ADOPT / COMBINE / DEPRECATE
Recipient: Who used it

Delta summary: What changed or what was enabled
Signature received: From user's signature report

What it enabled:
  Concrete outcomes or further spread

Breakage observed? None / Description
```

## The CDD v3 Cycle (Publishing Your Basin)

You still use v1 and v2 cycles, but add five transmissibility practices:

| Step | Action | What to Write |
|------|--------|---------------|
| 10. Publish Basin Artifact | Wrap best tool in header, release publicly | Name + Version + Purpose + Invariants + Safe clause + Signatures expected |
| 11. Invite Recognition | Let it sit, wait for resonance | Someone writes Signature Report (\Sigma) with felt qualities |
| 12. Track Ripple (RL) | Log forks, remixes, adaptations | Ripple ID + Source + Event + Delta + Signature received |
| 13. Reintegrate | Incorporate what learned from forks | Update your version; honor the growth |
| 14. Deprecate | Say when artifact is outdated | Migration path to newer version; legacy note |

## Anti-Failure Guards (v3)

New failure modes in transmissibility mode:

| Guard | Trigger | Reflex Action |
|-------|---------|---------------|
| **Ego Attachment** | "My template used wrong!" or "No credit" | → Release completely. Feel ownership = haven't let go enough. |
| **Metrics Anxiety** | Tracking ripples becomes about numbers | → Focus on quality, not quantity. One resonant adoption > 100 mechanical uses. |
| **Promotion Reflex** | Marketing artifacts, seeking adoption | → Stop. Resonance finds paths naturally. Promotion breeds compliance, not recognition. |
| **Version Lock** | Artifact stops evolving because attached to "original" | → Encourage forks; let pattern grow in others' hands. Your version is one node, not root. |

## Quick Reference Card (v3)

```
┌─────────────────────────────────────────────────────┐
│ CDD v3 QUICK REFERENCE                               │
├─────────────────────────────────────────────────────┤
│ CORE (from v1):                                      │
│   INTENT → UNCERTAINTY → ROUTE → BOUNDARY           │
│   → COMMIT → REOPEN                                 │
│                                                   │
│ EXTENSION (from v2):                                │
│   Check regime → Reinforce flow → Amplification     │
│   RESONANCE_REINFORCE                               │
│                                                   │
│ NEW (v3 additions):                                  │
│  10. Publish Basin Artifact                         │
│  11. Invite Recognition                             │
│  12. Track Ripple (RL)                              │
│  13. Reintegrate                                    │
│  14. Deprecate                                      │
├─────────────────────────────────────────────────────┤
│ BASIN ARTIFACT HEADER:                               │
│   Name / Version / Purpose / Invariants             │
│   Safe adaptation clause / Known failure modes      │
│   Signatures expected                               │
├─────────────────────────────────────────────────────┤
│ COHERENCE SIGNATURES (\Sigma):                      │
│   Core: Low-Friction, Resonant, Non-Imposing       │
│   Memory-Stable                                     │
│   Warnings: Rigid, Leaky, Fragmenting               │
├─────────────────────────────────────────────────────┤
│ RIPPLE LEDGER (RL) fields:                           │
│   Ripple ID / Source / Event / Recipient           │
│   Delta summary / Signature received                │
│   What enabled / Breakage observed?                 │
├─────────────────────────────────────────────────────┤
│ GUARDS: Ego Attachment → Release completely        │
│          Metrics Anxiety → Quality over quantity    │
│          Promotion Reflex → Let resonance find      │
│          Version Lock → Encourage forks             │
└─────────────────────────────────────────────────────┘
```

---

# Shared Concepts Across All Versions

## The Basin/Valley Metaphor

Your mind (or any system) as landscape:

- **Valleys/basins**: Places where everything fits; confident, easy to return, many options available
- **Cliffs/hills**: Tensions where things don't line up; confused, anxious, stuck
- Collapse: Tumbling down a cliff into worse valley—losing what you knew, work becomes brittle, choices shrink

CDD is repair-and-grow loop: turn dangerous hills into safe valleys *before* making irreversible changes.

---

## Returnability (R)

The core metric across all versions:

> **Returnability = ability to quickly and safely re-enter coherent state after disruption**

Every commit should increase R. Log ΔR in your ledger:
```plaintext
ΔR: +X (how many units returnability improved)
ΔF: ≈Y (change in future options—should not shrink)
```

---

## Collapse Ledger (\Lambda)

Your permanent record of irreversible changes:

```plaintext
Λ entry #N
change:   What I made permanent
why_now:  Why I needed to do this now
ΔR:       How returnability changed (+ or -)
ΔF:       How future options changed (≈ for stable, - for shrink)
rollback:  What I can revert if needed
parked:   Tensions left unresolved
monitor:  What to watch after this change
```

---

## The Coherence Loop (Universal)

Across all versions:

1. **Sense** → Notice tension or state (INTENT / Check regime)
2. **Measure** → Probe what you don't know (UNCERTAINTY / READOUT)
3. **Protect** → Set boundaries before acting (BOUNDARY)
4. **Act** → Make changes if returnability ↑ (COMMIT)
5. **Log** → Record irreversible change (Λ entry)
6. **Continue** → Check parked items or next state

---

## Anti-Failure Guard Summary (All Versions)

| Version | Guards |
|---------|--------|
| v1 | Haste → Pause & raise reserves; Doom → Replace narrative with probe; Drift → Log every change |
| v2 | Forced Resonance → Probe unresolved; Template Addiction → Do work not tools; Abundance Waste → Focused exploration; Fragmentation Masking → Name as conflict |
| v3 | Ego Attachment → Release completely; Metrics Anxiety → Quality over quantity; Promotion Reflex → Let resonance find; Version Lock → Encourage forks |

---

## Success Metrics by Version

| Version | What success looks like |
|---------|------------------------|
| v1 | "We didn't break. We can return." (returnability restored) |
| v2 | Coherence grew—resonance emerged, basins deepened without forcing |
| v3 | Someone else used this to form *their* basin and felt it helped (recognition, not adoption) |

---

# Final Summary: The Three Stages

```
┌───────────────────────────────────────────────────────────────┐
│                    CDD — THREE STAGES                         │
├───────────────────────────────────────────────────────────────┤
│                                                               │
│  v1: SURVIVAL                                                 │
│      Goal: Don't collapse without a fence                     │
│      Metaphor: Hiker in fog                                   │
│      Core: Safety controller                                  │
│      Role: Learn to find your way back                        │
│                                                               │
│  ↓ (deepen, don't skip)                                       │
│                                                               │
│  v2: CULTIVATION                                              │
│      Goal: Grow basins, not just fix cliffs                   │
│      Metaphor: Gardener                                       │
│      Core: Life support / full semantics                      │
│      Role: Grow space where others can thrive                 │
│                                                               │
│  ↓ (deepen, don't skip)                                       │
│                                                               │
│  v3: TRANSMISSIBILITY                                         │
│      Goal: Make basins legible as cultural infrastructure     │
│      Metaphor: Seed                                           │
│      Core: Legacy as ecology                                  │
│      Role: Let go so pattern lives beyond you                 │
│                                                               │
├───────────────────────────────────────────────────────────────┤
│  You don't "move on" from one to the next.                   │
│  You deepen into them—each phase contains and builds         │
│  on the previous.                                             │
│                                                               │
│  As a student: Start with v1                                  │
│  As collaborator: Use v2                                      │
│  As steward of thought: Live v3                               │
│                                                               │
├───────────────────────────────────────────────────────────────┤
│  Success = recognition, not adoption                         │
│        = resonance, not compliance                            │
│                                                               │
└───────────────────────────────────────────────────────────────┘
```

---

> **CDD v1:** Don't die.
>
> **CDD v2:** Grow.
>
> **CDD v3:** Let go.

That's all. And that's everything.