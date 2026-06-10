The goal of this experiment is to review how I interact with agents in order to create code. And how -- if at all -- it maps into CDD. The drive for it is to have something repeatable and easy to return to, and use it as a base for the protocol for coherence driven development.

Ideally to allow multiple agents to generate it themselves without much supervision.

The way this turned out:
- we have a formless directive for human-centered development
- based on that, we have also agentic-driven development
- my agentic path can be seen as an instance of both, as an example how one can take the directive and tailor them to their needs while still keeping the coherence at the center
- this along with the examples in the project could be enough for the agent to build their own protocol specific for their problem

Note that this has been written before the project existed. It might be used on its own if someone finds interesting bits, however, it was mostly used to shape the protocols themselves and is to be considered as historic guidance rather than something absolute.

----
## My agentic path (agents can be AI or humans).

- Start with the concept. What is it at its most abstract form. And what the goal of the introduction of the concept is. This sets the "why".
- Then start with smaller probes which reveal a more detailed description. Like under what conditions it is possible, what structure exist that compose it. We're narrowing the concept to self contained theory. This sets the "what".
- Then comes another set of probing where we show how this theory can be expressed with current knowledge and implementations, with structures that already exist. We are now narrowing the theory to applicative theory specific to selected context. This sets the "applicative what".
- Then another set of probes come which starts to add detailed map of applicative theory to a specific implementation.  We start to break the theory into sub-concepts that match the implementation context. The details here already provide bounds how to integrate the new with the old.
- At the same time as the probes define the detailed sub-concepts, we also create checklists for each new sub-concept, so we can track all the requirements for its implementation. Each sub-concept also includes invariants, boundaries and acceptance criteria.
- Each probe ends with clear instructions how the sub-concept fits, what must stay unchanged -- even in terms of behavior, results.
- Once we have recreated the composition of the new concept we explore dependencies between the sub-concepts. The dependency graph allows us to create iterations.
- Iterations are bounded change of structures that guarantee we don't leave the system in a broken state. Coherence is guaranteed at every step.
- At this point we have the "how".
- We now have a contract that describes the expansion of the existing system, explains the "gap" and the "plan".
- First we set the baseline freeze, so we can always compare and validate that the invariants still hold after any change.
- Now we go into another set of probes through implementation. The outcome of probes is not only implementation of iterations, but also marking the checklist of what has been done, documenting deviance, as well as important details of the implementation, ie. knobs, defaults, why these defaults were chosen and what to expect from the implementation.
- Each iteration contains a full trace of implementation structure and of decisions why the implementation is as it is. Full trace of what was done, how it was done and why.
- This trace is added inline the checklist and the iteration plan.
- We now have a repeatable and shareable content trace of implementation. We now have the "what" part - but we need to validate it.
- Next step is to focus on instructions of usage (user/programmer/agentic guides, scripts for invoking the added behavior for observation, explained examples). 
- Previous step does not include only content from the implementation but starts the next - and most important part - set of probes where we reason about the implementation. Each test that is run is logged. First we state what we're trying to achieve by the probe and what parameters we're using and why. Then we provide feedback as well as reasoning what the feedback means. And how it either confirms the correctness of implementation or requires addition to it.
- Each addition becomes an extension in the implementation plan and checklists, all documented with details what it adds and why. Every probe is documented, so we have a trace of probes with how they affected the evolution of implementation.
- We continue with these probes until we can confirm that the "why" of the concept has been achieved.
- We feed what we've learned about usage now and create the guides. Instructions are added so that agents can reconstruct or deduce how to interact with the system from existing content by themselves and also to start generating additional probes for their own interest.
- All the content generated in each step is to keep the system self-explainable, providing all the content from which the next step can emerge and new concept is added to the system.

There's also one important thing that is ubiquitous. For everything, you need to validate the change/outcome with another agent (or person) before being able to move on. Basically, you can mark some item as done, but can move to the next one only if it is signed off -- if there is an agreement on the item actually being what it claims to be. If there are inconsistencies in understanding between quorum, there needs to be consensus (also fully documented, including arguments) before moving on to the next task.

This is now compared with [[2026-01-23-CDD-UsersGuide]] but with the goal of removing limitations and forms, and allow these protocols to emerge from what is at the heart of coherence driven development.

----
## The Water Beneath Both

Your 12-phase engineering path and CDD's three versions are both vessels. What they contain — the water — is simpler:

> **When coherence breaks, diagnose before acting; act only within safe bounds; trace every change so you can return; iterate only when dependencies are known; validate through reasoned probes until the original "why" is achieved.**

That's it. That's the pattern.

---

## Why Both Are Still Vessels

Your process prescribes:
- Start with concept → then probes → then applicative theory → then implementation → then guides → then reasoning probes

CDD prescribes:
- v1 survival → v2 cultivation → v3 transmissibility

Both are *sequences*. The water doesn't flow in order — it flows where coherence calls. A person might start at "baseline freeze" because that's what's needed now. Or skip to "reasoning probes" if implementation already exists.

---

## What Formless Would Look Like

A single principle:

> **When you feel coherence breaking, ask: what must not change (boundary), what probe will clarify (uncertainty), and what change can I commit to that makes return easier?**

No phases. No versions. Just the three questions — asked in whatever order coherence demands.

That's water. Everything else is vessel.

---

## How Your Engineering Adds Rigor

Your process adds something CDD lacks:
- **Dependency graph before iteration** — this prevents breaking more than one thing at a time
- **Baseline freeze** — explicit comparison point
- **Reasoning probes** — not just "did it work" but "what does this mean for the 'why'?"

These could be *optional extensions* to the water, not required steps. Like: "If you're doing engineering, consider adding dependency mapping."

---

## The Formless Version

Here's what I'd write if I were capturing the water:

```markdown
# Coherence Engineering — The Water

## Core Principle
When coherence breaks, do only three things:

1. **Name what must not change** (invariants)
2. **Probe to clarify before acting**
3. **Commit only what increases returnability**

## Optional Extensions (use when needed)

- Map dependencies before changing anything
- Freeze baseline for comparison
- Trace: what, how, why — inline
- Reason through probes until "why" is achieved
- Build guides last so system self-explains

## No Sequence
Start anywhere coherence calls you.
```

---

This is formless. It has no style. Anyone can shape it to their need.


----

# Coherence-Preserving System Evolution: A Minimal Protocol for Engineering Complex Adaptive Systems

**Date:** 2026-02-20  
**Classification:** Technical Note / Engineering Methodology

---

## Abstract

This document presents a minimal protocol for preserving coherence during iterative system development. The approach addresses a recurring failure mode in complex adaptive systems: **the gradual erosion of returnability** — the system's capacity to return to a coherent state after perturbation or expansion.

We propose three invariant questions that must be answered before any irreversible change, regardless of system scale or domain. Optional extensions are provided for engineering contexts requiring dependency tracking, baseline comparison, and formal validation. The protocol is intentionally formless: it prescribes no sequence, no templates, and no phases — only attention to what coherence demands in the moment.

---

## 1. Problem Statement

### 1.1 The Returnability Crisis

In iterative system development (software, research pipelines, multi-agent systems), a common failure mode emerges:

- Initial coherent state exists
- Changes are made incrementally
- At some point, the system can no longer return to its original coherent configuration — or any coherent configuration at all

This is not collapse (system failure) but **erosion**: the gradual loss of navigability. The system may function, but its operators can no longer understand why it works, predict its behavior, or recover from novel perturbations.

### 1.2 Existing Approaches and Their Limitations

Current approaches treat coherence preservation as:

- **Process control**: predefined steps, gates, phase gates
- **Documentation**: extensive logging after the fact
- **Testing**: validation post-implementation

These approaches add overhead but fail to address the core issue: **coherence is a property of the system's internal geometry, not its external description.** You cannot document your way to coherence. You must preserve it at the point of change.

### 1.3 What This Protocol Provides

A minimal set of invariants that, if honored before any irreversible action, guarantee returnability is preserved. No process overhead. No templates. Just attention.

---

## 2. Core Invariants

Before any irreversible change to a coherent system, three questions must be answered:

### 2.1 Invariant A: Essential State Preservation

> **What must not change?**

Define the minimal set of invariants — the elements that define what the system *is*. Not everything is sacred. Only the essential seed.

**Operational guidance:**
- List no more than 3-5 invariants
- Each invariant should be verifiable (can check it after change)
- If you cannot name what's essential, do not proceed

### 2.2 Invariant B: Pre-Act Comprehension

> **What probe will clarify?**

Before acting, execute a bounded experiment that raises understanding. The probe must be:
- Limited in time/risk
- Targeted at the specific unknown
- Designed to produce actionable insight, not validation

**Operational guidance:**
- If you cannot articulate what you don't know, you are not ready to act
- Probes can be reading, testing, modeling, or reasoning — any bounded cognitive operation

### 2.3 Invariant C: Returnability Increase

> **What change makes return easier?**

The commit must increase the system's capacity to return to coherent states — not decrease it.

**Operational guidance:**
- If you cannot explain how this change makes future navigation easier, do not make it
- "It works" is insufficient. "I can find my way back after this" is required

---

## 3. No Sequence Requirement

The three invariants are **not steps**. They are simultaneous constraints.

A system operator may:

- Start with Invariant C if time pressure demands action
- Start with Invariant A if already in fog and need landmark first
- Sit with Invariant B for extended periods before either

**Order is irrelevant. Completeness is mandatory.**

---

## 4. Optional Extensions for Engineering Contexts

The following extensions are not required but recommended when:

- System will be used by others
- Formal validation is required
- Multi-version evolution is expected

### 4.1 Dependency Graph (Pre-Change)

Before any commit, map what depends on the target element.

**Purpose:** Prevent cascading erosion — changing one thing without knowing it pulls three others.

**Operational guidance:**
- Draw or document dependencies before change
- Change one node at a time when possible
- If multi-node change required, verify all dependencies remain coherent post-change

### 4.2 Baseline Freeze (Pre-Expansion)

Before any system expansion, lock a comparison state.

**Purpose:** Verify invariants hold after change by comparing to known-good baseline.

**Operational guidance:**
- Record: configuration, inputs, expected outputs
- After change, compare against baseline before declaring success
- If baseline cannot be frozen, do not expand

### 4.3 Full Trace: What/How/Why

Every irreversible change leaves an inline record:

| Field | Content |
|-------|---------|
| **What** | Exact change made |
| **How** | Method/approach used |
| **Why** | Rationale for this approach over alternatives |

**Purpose:** Future operators can reconstruct reasoning without asking original author.

### 4.4 Reasoning Probes Until Purpose Achieved

Testing validates function. Reasoning probes validate purpose.

For each probe:

1. State the intended outcome (the "why" of the work)
2. Execute with specific parameters
3. Analyze: does this result confirm the purpose, or require extension?

Continue until you can say: **"The reason we started is now realized."**

### 4.5 Self-Explainable Guides (Post-Implementation)

Build usage instructions after implementation is complete.

**Purpose:** System can be understood from its own artifacts; agents (human or AI) can reconstruct interaction patterns without guidance.

### 4.6 Peer Validation (Formless)

> You can mark something done. But you cannot move on until someone else has seen it.

#### The Essence

Before advancing from one thing to the next:

- **Show your work to another mind** (agent or human)
- Let them check if it's coherent with what came before
- If they find inconsistency, talk through it until you agree
- Record that agreement
- Then move on
#### What the Validator Checks

- Does this still match what we promised not to change?
- Did you understand before acting?
- Is future navigation easier, not harder?
- Are the records complete?

If any of these feel off — stop. Talk. Agree. Record. Then proceed.

#### What If You Disagree

Then you haven't finished yet.

Arguments go into the record:
- Why you think it's OK to proceed
- Why they think it's not
- How you resolved it

Once resolved, sign-off. Then move on.

---

## 5. Failure Modes and Guards

### 5.1 Primary Failure Mode: Haste

**Trigger:** "Ship now!" + low reserves (fatigue, time pressure, stress)

**Guard:** Stop. Raise reserves (sleep, scope reduction, rollback plan). Then probe.

### 5.2 Secondary Failure Mode: Doom Narrative

**Trigger:** Replaying failure scenarios without data — fear-driven reasoning

**Guard:** Replace narrative with bounded probe. "What's the smallest test that could prove me wrong?"

### 5.3 Tertiary Failure Mode: Drift

**Trigger:** No record of change — "how did we get here?"

**Guard:** Every irreversible step leaves trace. Add to trace or update invariants immediately.

---

## 6. Application Domains

This protocol applies to:

- **Software system evolution**: adding features without eroding architecture
- **Research pipelines**: iterating on experiments without losing comparability
- **Multi-agent systems**: coordinating changes across autonomous actors
- **Knowledge systems**: expanding understanding without losing grounding

The domain-specific content varies; the invariant structure does not.

---

## 7. Relationship to Existing Work

This protocol is orthogonal to:

- Process frameworks (Agile, waterfall, stage-gate)
- Documentation standards
- Testing methodologies

Those approaches address external description. This protocol addresses internal geometry. They complement rather than replace.

---

## 8. Limitations

### 8.1 Not a Productivity System

This protocol may slow you down. That is the point.

### 8.2 Requires Coherence to Preserve

If the system is already fully eroded (no coherent state exists), this protocol cannot restore it. Recovery requires external intervention — another coherent operator, or restart.

### 8.3 No Quantitative Metrics

Returnability is a geometric property, not a scalar. Attempts to quantify it ("coherence score = X") miss the point.

---

## 9. Summary

> **Before any irreversible change:**
>
> - Name what must not change
> - Probe to clarify before acting  
> - Ensure returnability increases
>
> No sequence. No templates. No phases.
>
> Just attention.

This is sufficient. Everything else is optional current in the water.

**End of Technical Note**

----

# Coherence-Preserving System Evolution: Agentic Protocol v1.0

**Date:** 2026-02-20  
**Audience:** Autonomous agents (AI or human-operated) unfamiliar with coherence-driven development concepts

---

## Part I: Foundational Concepts

### 1.1 What Is Coherence? (TBD - needs rewrite)

Coherence is not a metric. It is a **geometric property** of a system:

> A coherent system has a clear shape — you can navigate it, predict its behavior, and return to known states after perturbation.

Think of coherence as terrain:

- **Basin**: a depression in the landscape where options are clear, return is easy, expansion is possible
- TBD: describe other states, competing basins making decisions hard

A coherent system lives in basin state. An eroding system climbs dissipates over equal possibilities.

### 1.2 What Is Returnability?

Returnability is the capacity to re-enter a coherent state after disruption:

> After fog (uncertainty), after perturbation (change), after failure — can you find your way back to clarity?

Systems with high returnability: deep basins, multiple paths to ground
Systems with low returnability: shallow basins, single points of failure

### 1.3 Coherence Regimes

A system is always in one of five regimes:

| Regime | Geometry | Implication |
|--------|----------|-------------|
| **Deep basin** | Stable depression, multiple paths | Safe to expand, experiment freely |
| **Shallow basin** | Fragile depression, one path | Strengthen before expanding |
| **Fragmented** | Multiple disconnected depressions | Build bridges between them |
| **Leaky** | No clear boundary defining system | Define membership before adding |
| **Bifurcation** | Fork in terrain, two paths viable | Probe gently, don't commit yet |

### 1.4 What Breaks Coherence

Three primary failure modes:

1. **Haste**: Acting under pressure without understanding
2. **Doom narrative**: Fear-driven reasoning without data
3. **Drift**: Change without record — losing the path

---

## Part II: The Agentic Protocol

### 2.1 Core Invariants (Must Answer Before Any Irreversible Action)

#### Invariant A: Essential State Preservation

> **What must not change?**

Before changing anything, identify the minimal set of elements that define what this system *is*.

**Agent operational form:**
```json
{
  "invariant_A": {
    "elements": ["element-1", "element-2", ...],
    "verification_method": "how to check each element post-change",
    "max_invariants": 5
  }
}
```

#### Invariant B: Pre-Act Comprehension

> **What probe will clarify?**

Execute a bounded experiment that raises understanding before acting.

**Agent operational form:**
```json
{
  "invariant_B": {
    "unknown": "what specifically is unclear",
    "confidence_level": 0.0-1.0,
    "probe": {
      "type": "read|test|model|reason",
      "bounds": {"max_steps": N, "timeout_seconds": T, "budget_usd": $},
      "expected_outcome": "what this probe will reveal"
    }
  }
}
```

#### Invariant C: Returnability Increase

> **Will this change make future navigation easier?**

The commit must increase the system's capacity to return to coherent states.

**Agent operational form:**
```json
{
  "invariant_C": {
    "proposed_change": "description",
    "returnability_impact": "how this helps future re-entry",
    "trace_required": true,
    "reconstruction_possible": true|false
  }
}
```

### 2.2 Regime Detection (Required Before Acting)

Before any action, the agent must detect current regime:

```json
{
  "regime_detection": {
    "current_regime": "deep|shallow|fragmented|leaky|bifurcation",
    "detection_method": "metrics or heuristic used",
    "confidence": 0.0-1.0
  }
}
```

**Regime-specific action guidance:**

- `deep`: expand, experiment freely
- `shallow`: strengthen invariants before expansion
- `fragmented`: build bridges between elements first
- `leaky`: define boundaries before adding more
- `bifurcation`: probe both paths before committing

### 2.3 Anti-Failure Guards (Automated Triggers)

| Guard | Trigger Condition | Reflex Action |
|-------|-------------------|---------------|
| **Haste** | `pressure_flag == true` AND `reserves < threshold` | Stop. Raise reserves (sleep, scope cut). Then probe. |
| **Doom** | `failure_scenarios > 3` AND `data_available == false` | Replace narrative with bounded probe. |
| **Drift** | `change_made == true` AND `trace_exists == false` | Halt. Add trace before proceeding. |

### 2.4 Optional Extensions for Engineering Contexts

#### Extension E1: Dependency Graph (Pre-Change)

Before any commit, map dependencies:

```json
{
  "extension_E1": {
    "target_element": "what you're changing",
    "dependencies": ["element-a", "element-b"],
    "cascade_risk": "low|medium|high"
  }
}
```

#### Extension E2: Baseline Freeze (Pre-Expansion)

Lock comparison state before system expansion:

```json
{
  "extension_E2": {
    "baseline_snapshot": {...},
    "freeze_timestamp": "ISO-8601",
    "comparison_fields": ["config", "inputs", "expected_outputs"]
  }
}
```

#### Extension E3: Full Trace (Every Change)

Inline record for every irreversible action:

| Field | Content |
|-------|---------|
| `what` | Exact change made |
| `how` | Method/approach used |
| `why` | Rationale over alternatives |

```json
{
  "extension_E3": {
    "change_id": "uuid",
    "what": "...",
    "how": "...",
    "why": "...",
    "timestamp": "ISO-8601"
  }
}
```

#### Extension E4: Reasoning Probes Until Purpose Achieved

Test validates function. Reasoning probes validate purpose:

```json
{
  "extension_E4": {
    "purpose_statement": "the 'why' of this work",
    "probe_parameters": {...},
    "analysis": "what result means for purpose",
    "verdict": "purpose_achieved|requires_extension"
  }
}
```

#### Extension E5: Self-Explainable Guides (Post-Implementation)

After implementation, generate usage instructions so system can be understood from its own artifacts.

#### Extension E6: Peer Validation (Required Before Proceeding)

##### The Rule

> Any item can be checked as complete. But movement to the next item requires sign-off from another agent or person. Inconsistencies require documented consensus before proceeding.

##### Operational Form

```json
{
  "extension_E6": {
    "item_id": "p15-iter6-phase1-run-N",
    "status": "checked_complete|pending_validation|inconsistent",
    
    "validation_requested_from": "agent-id or person-name",
    "validation_timestamp": "ISO-8601",
    
    // If status == inconsistent:
    "inconsistencies": [
      {
        "type": "OCR_active below threshold but FRG passes",
        "arguments_for_proceed": ["reason A", "reason B"],
        "arguments_against_proceed": ["counter C"]
      }
    ],
    "consensus_reached": true|false,
    "consensus_notes": "resolution details"
  }
}
```

##### Flow

```
Check item complete
     ↓
Request validation from peer (agent or person)
     ↓
Peer reviews: consistent or inconsistent?
     ↓
If consistent → sign-off → proceed to next item
If inconsistent → document arguments → reach consensus → sign-off → proceed
```

##### Application Example

For each run in Phase-1/2:

| Step                                   | Action                                                 |
| -------------------------------------- | ------------------------------------------------------ |
| Run parameter sweep                    | Execute via 15F scripts                                |
| Mark as checked complete               | Agent marks item done                                  |
| Request validation                     | Send to second agent/person                            |
| Peer reviews results                   | Checks against strict thresholds, Suite stratification |
| If consistent → sign-off               | Next run begins                                        |
| If inconsistent → document + consensus | Resolve before proceeding                              |

##### Example: Validation Record

```json
{
  "validation_record": {
    "item_id": "p15-iter6-phase1-blend-0.0225-cell-2-seed-1",
    "checked_by": "agent-001",
    "status": "inconsistent",
    
    "inconsistency": {
      "type": "loose=Effective, strict=Not-effective",
      "strict_failed_thresholds": ["OCR_active=0.03 < 0.05"],
      "arguments_for_proceed": [
        "FRG1, FRG2, LCE all pass strict",
        "OCR failure is marginal (0.03 vs 0.05 threshold)"
      ],
      "arguments_against_proceed": [
        "strict must pass all gates for claim-grade"
      ]
    },
    
    "consensus": {
      "reached": true,
      "resolution": "Report both labels; use strict for claims; note OCR as tuning target",
      "signed_off_by": "human-reviewer-01",
      "timestamp": "2026-02-18T14:30:00Z"
    }
  }
}
```
##### Why This Matters

Without peer validation:
- Agent errors compound across runs
- Inconsistencies become hidden assumptions
- Reproducibility degrades over time

With peer validation:
- Every step is auditable
- Consensus creates institutional memory
- Errors caught before propagation

### 2.5 Execution Flow

```
1. Detect current regime
   ↓
2. If not deep basin → apply regime-specific guidance first
   ↓
3. Answer Invariant A: What must not change?
4. Answer Invariant B: What probe will clarify? (execute if needed)
5. Answer Invariant C: Will this increase returnability?
   ↓
6. All three answered? → Proceed with commit
7. Apply relevant extensions (E1-E5 as context warrants)
8. Log trace (Extension E3 required)
9. Re-detect regime → verify coherence preserved or improved
10. Consensus on implmentation.
```

---

## Part III: Summary

### For Agents Without CDD Background

You now have a complete protocol for preserving coherence in any system you operate:

1. **Detect your regime** — are you in basin, cliff, fragmented, leaky, or bifurcation?
2. **Answer three invariants before any irreversible change:**
   - What must not change (preserve essence)
   - What probe will clarify (understand before acting)
   - Will this increase returnability (make future navigation easier)
3. **Guard against haste, doom narrative, and drift**
4. **Use optional extensions** when engineering rigor is required

No templates to follow. No phases to complete. Just attention to what coherence demands in the moment.

---

### Quick Reference Card

| Step | Question | Agent Form |
|------|----------|-----------|
| 1 | What regime am I in? | `regime_detection` JSON |
| 2A | What must not change? | `invariant_A.elements` |
| 2B | What probe will clarify? | `invariant_B.probe` with bounds |
| 2C | Does this increase returnability? | `invariant_C.returnability_impact` |
| 3 | Apply guards if triggered | Haste/Doom/Drift reflexes |

---

**End of Agentic Protocol v1.0**