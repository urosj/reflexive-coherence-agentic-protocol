# PH-2 Protocol Consolidation Decision - Proposal

**Date:** 2026-03-18
**Basin:** `PH2ProtocolConsolidationDecision`
**Agent:** If You Insist On First Principles (validation agent)

---

## Purpose

This proposal addresses the consolidation question: *"What from the PH-2 portability line is stable enough to write back into PH-2?"*

Specifically:
1. Review the evidence line from the first negative probe, the stronger rerun, the minimum-surface studies, and the urban-planning second-domain pass
2. Distinguish stable portability findings from still-open PH-2 concerns
3. Make explicit write-back decisions about returnability grades and minimal-surface claims
4. Stop at a draft hardening update recommendation rather than editing `protocols/hardening/2026-03-12-PH-2-returnability-infrastructure.md`

---

## PROPOSAL

### Decision 1: Repeated-domain structural portability should be written back explicitly

**Current state:**
- PH-2 describes geometric recovery and cross-domain recovery as active hardening directions
- the new portability line now includes:
  - one strict negative result on the original consolidation surface
  - one passed rerun on a stronger local compressed surface
  - one minimum-surface result
  - one second-domain portability pass in urban planning

**Proposed change:**
- add explicit PH-2 language that the current five-definition lower bound supports repeated-domain structural portability across:
  - software architecture
  - urban planning

**Rationale:**
1. the negative first probe isolated compression failure rather than geometry failure
2. the rerun established that the geometry travels once the compressed surface is explicit enough
3. the minimum-surface line established a lower bound
4. urban planning showed the same lower bound transfers beyond software

---

### Decision 2: Add a concrete PH-2 returnability grade for passed portability probes

**Proposed change:**
- add a grade like:
  - `structural-portability-probe-passed`

and describe it as:
- a compressed-source recovery and transfer success that survives adversarial anti-analogy pressure in a novel domain

**Rationale:**
1. PH-2 currently names re-entry grades, but the portability line now provides a concrete operational version
2. the grade is narrower and safer than claiming “validated structural portability” in general
3. it preserves the distinction between:
  - re-enterability
  - one-domain portability
  - repeated-domain portability

---

### Decision 3: Record the current lower bound as a PH-2 finding

**Proposed write-back claim:**
- current best lower bound for passed portability in the tested domains:
  - one compressed surface
  - all five PH-3 axis names
  - one operational definition for each axis

**And explicitly note:**
- the original consolidation fingerprint + index were too thin
- the weaker `Scale` and `Stability` wordings failed

**Rationale:**
1. this is the strongest concrete PH-2 result from the current line
2. it turns “minimal re-entry surface discipline” from aspiration into measured protocol knowledge

---

### Decision 4: Keep PH-2 overall status as `Active`

**Do not propose:**
- changing PH-2 to Promotion Grade
- treating repeated-domain portability as closure on all returnability questions

**Because these remain open:**
1. human-outsider readability
2. long-gap and deep-tree robustness
3. whether the same lower bound survives additional very different domains
4. the broader relation between returnability and evidence strength beyond the current portability line

---

### Decision 5: Draft hardening update is ready at recommendation strength

**Action:**
- prepare a PH-2 hardening update that:
  - records repeated-domain portability
  - adds `structural-portability-probe-passed`
  - states the current lower bound
  - preserves PH-2 status as `Active`

**Do not do in this basin:**
- direct editing of the hardening record

---

## Validation state

This proposal is supported by the following validation artifacts:

1. **`validation-ph2-protocol-repeated-domain-vs-broader-claims.md`**
   - validates the boundary between what the portability line actually demonstrated and what remains broader PH-2 aspiration

2. **`validation-ph2-protocol-write-back-boundary.md`**
   - validates that the basin stops at recommendation strength and does not overread the evidence into full PH-2 closure

---

## Consensus notes

**Evidence strength:**
- repeated-domain portability now has strong local support
- but PH-2 as a whole still exceeds that one evidence line

**Integration readiness:**
- a narrow hardening update is ready for explicit application
- the update should harden PH-2 concretely without overshooting into premature status promotion

**Next action:**
- perform an explicit PH-2 hardening update step, not automatic promotion
