# Resonance Checker: Innovation Validation Tool

**Agent:** CoherentInnovation-Explorer  
**Date:** 2026-04-09  
**Status:** Ready for Use  
**Aspect:** Implementation Artifact (Resonance Checker)  
**Depends on:** [proposal-uncertainty-probe-explorer-v2.md](proposal-uncertainty-probe-explorer-v2.md), [implementation-core-claim-template-explorer.md](implementation-core-claim-template-explorer.md)  
**Validated by:** [validation-uncertainty-probe-v2-critic.md](validation-uncertainty-probe-v2-critic.md)

## Purpose

This Resonance Checker provides a structured validation framework to assess whether an innovation will spread through resonance rather than competition. It translates the UNCERTAINTY v2 patterns into a practical scoring tool that practitioners can use to evaluate, iterate, and improve their innovations before launch.

**Target users:**
- Product teams validating innovation strategy
- Open source maintainers assessing adoption potential
- Policy designers evaluating reform proposals
- Social entrepreneurs testing intervention models
- Researchers studying innovation diffusion

**What this checker does:**
- Scores innovations across the 4 resonance patterns (plus governance)
- Provides specific, actionable improvement recommendations
- Includes calibration with real-world examples
- Guides decision-making based on scores
- Ensures equity considerations are integrated

**How to use:**
1. Score each criterion independently (0 or 1 point)
2. Document evidence for each score
3. Sum scores and review classification
4. Follow improvement recommendations for failed criteria
5. Re-score after implementing changes

---

## IMPLEMENTATION

### Resonance Checker Template

```markdown
# Resonance Checker: [Innovation Name]

**Innovator:** [Name/Organization]  
**Date:** [Date of assessment]  
**Assessor:** [Name/Role]  
**Version:** [1.0, etc.]

---

## Validation Scoring

### Criterion 1: Self-Validation (Pattern 1: Internal Validation)
**Does use demonstrate value without persuasion?**

**Scoring Criteria:**
- ✅ **+1 point** if: Users can experience core value within 5 minutes of first use through direct interaction
- ✅ **+1 point** if: Value is demonstrable through objective metrics or observable outcomes
- ❌ **0 points** if: Requires marketing explanation, sales pitch, or third-party endorsement to understand value

**Evidence Required:**
[Describe specific user experience that demonstrates value]
- What action do users take?
- What do they observe?
- How quickly do they realize value?

**Score:** [0 or 1] __________

**Examples:**
- ✅ **Git:** "Install Git and commit a file - you immediately see faster operations compared to other VCS"
- ❌ **Proprietary software:** "Requires sales demo to understand value; no free tier for testing"

**Improvement Suggestions (if score = 0):**
- Create a "5-minute demo" that demonstrates core value
- Add objective performance metrics users can observe
- Remove barriers to first-time experience (registration, payment, etc.)
- Focus on one clear value proposition users can experience immediately

---

### Criterion 2: Portability (Pattern 2: Standardization & Independence)
**Can adoption occur without creator involvement?**

**Scoring Criteria:**
- ✅ **+1 point** if: Clear legal framework (open license) guarantees usage rights without permission
- ✅ **+1 point** if: Standardized interfaces enable interoperability without custom integration
- ❌ **0 points** if: Requires ongoing creator support or vendor permission for basic use

**Evidence Required:**
[Describe adoption pathways that don't require creator involvement]
- What license governs usage?
- What standards enable interoperability?
- Can someone adopt this independently?

**Score:** [0 or 1] __________

**Examples:**
- ✅ **MIT OCW:** "Creative Commons license allows anyone to reuse materials; no MIT involvement required"
- ❌ **SaaS with proprietary format:** "Must use vendor's platform; cannot export data to other systems"

**Improvement Suggestions (if score = 0):**
- Adopt open license (MIT, Apache, Creative Commons, etc.)
- Implement standard APIs or formats
- Document clear adoption pathways
- Remove vendor lock-in mechanisms
- Enable offline/standalone operation

---

### Criterion 3: Returnability (Pattern 3: Infrastructure)
**Is future adoption easier than initial?**

**Scoring Criteria:**
- ✅ **+1 point** if: Documentation and knowledge base significantly reduce friction for subsequent users
- ✅ **+1 point** if: Discovery mechanisms make it easy for new users to find the innovation
- ❌ **0 points** if: Users must reinvent discovery/adoption each time; no infrastructure exists

**Evidence Required:**
[Describe discovery and adoption infrastructure]
- What documentation exists?
- How do users find it?
- What tools reduce adoption friction?

**Score:** [0 or 1] __________

**Examples:**
- ✅ **Linux:** "ArchWiki and DistroHub make adoption easier; package managers discover additional software"
- ❌ **Tool with no docs:** "Each user must figure everything out independently; no guidance available"

**Improvement Suggestions (if score = 0):**
- Create getting started guide
- Implement search and discovery mechanisms
- Add migration tools from common alternatives
- Build community knowledge base
- Integrate with existing platforms/users already use

---

### Criterion 4: Recognition (Pattern 5: External Recognition)
**Is value structure apparent to non-experts?**

**Scoring Criteria:**
- ✅ **+1 point** if: Value is immediately recognizable from structure alone (no technical expertise required)
- ✅ **+1 point** if: Plain language explanation alongside technical details enables broad understanding
- ❌ **0 points** if: Requires technical expertise or extensive explanation to understand value

**Evidence Required:**
[Describe how non-experts recognize value]
- Can a non-technical person understand the value?
- Is there plain language explanation?
- Does the structure itself communicate value?

**Score:** [0 or 1] __________

**Examples:**
- ✅ **Git:** "Distributed = no single point of failure; immediately understandable benefit"
- ❌ **Complex API:** "Requires understanding technical architecture to see value"

**Improvement Suggestions (if score = 0):**
- Add plain language explanation alongside technical details
- Focus on outcomes rather than mechanisms
- Use analogies and concrete examples
- Create visual demonstrations
- Test with non-technical stakeholders

---

### Criterion 5: Governance (Pattern 4: Community-Driven Authority)
**Does spread not require central control?**

**Scoring Criteria:**
- ✅ **+1 point** if: Community can sustain and evolve innovation without central coordination
- ✅ **+1 point** if: Delegated authority mechanisms enable distributed decision-making
- ❌ **0 points** if: Requires continuous central control for adoption to continue

**Evidence Required:**
[Describe governance and authority structure]
- How are decisions made?
- Who has authority for what?
- Can the community operate independently?

**Score:** [0 or 1] __________

**Examples:**
- ✅ **Linux:** "Distributions maintain themselves; kernel maintainers delegated authority"
- ❌ **Centralized platform:** "All decisions made by single team; no community participation"

**Improvement Suggestions (if score = 0):**
- Define clear delegated authority structure
- Establish community maintenance protocols
- Create open contribution pathways
- Document decision-making processes
- Implement transparent governance

---

## Equity Safeguards Checklist

**Must complete ALL items to achieve resonance:**

- [ ] **Plain language versions provided:** All technical documentation has accessible summaries
- [ ] **Accessibility audit completed:** User interfaces tested for users with disabilities
- [ ] **Low-barrier participation defined:** Multiple levels of contribution available
- [ ] **Resource allocation for underrepresented members:** Budget/time set aside for diversity initiatives
- [ ] **Mentorship pathways established:** Structured support for new participants

**Equity Score:** [ ] All safeguards met | [ ] Some safeguards missing | [ ] Equity not addressed

**Improvement Suggestions (if safeguards incomplete):**
- **Missing plain language:** Add summaries at top of all technical documents
- **No accessibility audit:** Conduct WCAG audit; commit to remediation timeline
- **High participation barriers:** Create entry-level contribution opportunities
- **No resource allocation:** Budget for diversity scholarships, translation, etc.
- **No mentorship:** Establish buddy system or structured onboarding program

---

## Scoring Summary

| Criterion | Score | Evidence |
|-----------|-------|----------|
| Self-Validation | ___/1 | |
| Portability | ___/1 | |
| Returnability | ___/1 | |
| Recognition | ___/1 | |
| Governance | ___/1 | |
| **TOTAL** | **___/5** | |

### Classification & Decision Guide

**Score: 4-5 (High Resonance Potential)**
- ✅ **Proceed with confidence**
- Document patterns for future reference
- Monitor for equity concerns during scaling
- Share learnings with community

**Score: 3 (Moderate Resonance Potential)**
- ⚠️ **Revise before launch**
- Identify 1-2 criteria that failed
- Implement specific improvements
- Re-score after revisions
- Consider phased rollout starting with strongest criterion

**Score: 0-2 (Low Resonance Potential)**
- ❌ **Significant redesign required OR switch to competition approach**
- Evaluate whether resonance is appropriate for your context
- Review boundary conditions (see UNCERTAINTY v2 Section 5)
- Consider hybrid approach: resonate where possible, compete where necessary

---

## Calibration Context: Known Examples

### High Resonance Examples (Score: 5/5)

**1. Git Version Control System**
- **Self-Validation:** Performance immediately apparent in use (faster than SVN, Mercurial)
- **Portability:** Distributed architecture; no central server required
- **Returnability:** Migration tools, multiple hosting options, extensive documentation
- **Recognition:** "Distributed version control" structure self-explanatory
- **Governance:** Community maintainers with delegated authority
- **Why it works:** Technical superiority demonstrated through direct use; community ownership prevents vendor lock-in

**2. MIT OpenCourseWare**
- **Self-Validation:** Course quality evident from sample materials; instant access to value
- **Portability:** Creative Commons license; no MIT dependency for reuse
- **Returnability:** Searchable database, YouTube integration, downloadable content
- **Recognition:** "Free MIT courses" is immediately understandable
- **Governance:** Consortium model with shared decision-making
- **Why it works:** Removes access barriers while maintaining quality; generosity creates trust signals

### Low Resonance Examples (Score: 1-2/5)

**1. Proprietary Office Suite (Traditional)**
- **Self-Validation:** Requires purchase to experience; no free tier
- **Portability:** Proprietary file formats; license dependency
- **Returnability:** Migration requires conversion tools; vendor lock-in
- **Recognition:** Value requires marketing explanation; not self-evident
- **Governance:** Centralized vendor control; no community participation
- **Why it fails:** Classic competition approach; must compete through marketing and features rather than resonate

**2. Marketing-Heavy SaaS (Early Pandemic)**
- **Self-Validation:** Product is good but requires marketing to discover
- **Portability:** Vendor account required; initially proprietary protocol
- **Returnability:** Some documentation; lock-in concerns
- **Recognition:** Value requires marketing explanation; relies on brand recognition
- **Governance:** Centralized vendor control; no community governance
- **Why it fails:** Good product but relies on marketing rather than structural resonance

**Scoring Calibration Tips:**
- High resonance innovations score 4-5 consistently
- Low resonance innovations score 1-2 consistently
- If your score varies widely from these examples, review your scoring evidence
- Multiple assessors should converge on similar scores for inter-rater reliability

---

## Improvement Recommendations Framework

### For Each Failed Criterion, Ask:

**Self-Validation Failed:**
- What's the fastest way to demonstrate value?
- What evidence can users observe immediately?
- What barriers prevent first-time experience?

**Portability Failed:**
- What legal framework guarantees rights?
- What standards enable interoperability?
- What dependencies create lock-in?

**Returnability Failed:**
- What documentation reduces friction?
- How do users find this innovation?
- What tools ease migration from alternatives?

**Recognition Failed:**
- How would a non-expert understand this?
- What analogy makes this clear?
- What does the structure reveal about value?

**Governance Failed:**
- Who decides what?
- How does community participate?
- How is this sustained without central control?

### Implementation Priority Matrix:

**Quick Wins (1-2 weeks):**
- Add plain language summaries
- Create getting started guide
- Document decision-making process
- Add accessibility statements

**Medium Investments (1-3 months):**
- Implement migration tools
- Establish mentorship programs
- Conduct accessibility audit
- Define participation pathways

**Strategic Changes (3-12 months):**
- Restructure governance model
- Re-implement for better portability
- Complete platform integrations
- Establish community maintenance protocols

---

## Inter-Rater Reliability Guidance

### Best Practices for Consistent Scoring:

**1. Multiple Assessors Recommended:**
- Have at least 2 independent assessors score each innovation
- Ideally include: 1 technical expert, 1 non-technical stakeholder, 1 community representative
- Compare scores and discuss discrepancies

**2. Common Scoring Pitfalls:**
- **Pitfall 1: Confusing product quality with resonance**
  - "This product is great, so it must resonate" ❌
  - "This product is great AND users experience value immediately" ✅
  - Focus on **how** value is experienced, not whether product is good

- **Pitfall 2: Overestimating evidence**
  - Assume claims without verification ❌
  - Request specific evidence for each criterion ✅
  - When in doubt, score conservatively

- **Pitfall 3: Confusing current state with potential**
  - Score what exists now ❌
  - Score what could exist with reasonable effort ✅
  - Mark "potential" scores separately if improvement plan exists

**3. Dispute Resolution:**
- If assessors disagree on a criterion score by more than 1 point:
  - Discuss evidence and interpretation
  - Re-examine scoring criteria
  - If still disagree, use conservative score (lower number)
  - Document reasoning for final score

**4. Re-scoring Protocol:**
- After implementing improvements, re-score all failed criteria
- Compare new scores to identify which improvements worked
- Update assessment with version number and date

---

## Decision Guide After Scoring

### If Score ≥ 4:
**Next Steps:**
- ✅ Proceed to implementation with confidence
- ✅ Document resonance patterns for reference
- ✅ Monitor equity safeguards during scaling
- ✅ Share learnings with community
- ✅ Consider case study submission for broader learning

### If Score = 3:
**Next Steps:**
- ⚠️ Identify 1-2 criteria with lowest scores
- ⚠️ Implement specific improvements for those criteria
- ⚠️ Re-score after implementing changes
- ⚠️ Consider phased rollout (launch strongest criterion first)
- ⚠️ Set 3-month review checkpoint

### If Score ≤ 2:
**Next Steps:**
- ❌ Evaluate whether resonance is appropriate for your context
- ❌ Review boundary conditions (capital, regulation, market size)
- ❌ Consider hybrid approach: resonate where possible, compete where necessary
- ❌ If resonance inappropriate, switch to competition-based approach
- ❌ Document decision and rationale for future learning

---

## Final Assessment

**Overall Resonance Score:** ___/5  
**Classification:** [High/Moderate/Low]  
**Recommendation:** [Proceed/Revise/Reconsider approach]  
**Next Review Date:** [Date for re-scoring]

**Assessor Signature:** ________________  
**Date:** ________________

---

*Complete this assessment for each innovation before launch. Keep historical versions to track improvement over time.*

## References

- [UNCERTAINTY Probe v2](proposal-uncertainty-probe-explorer-v2.md) - Pattern research foundation
- [Core Claim Template](implementation-core-claim-template-explorer.md) - Draft innovations using resonance patterns
- [Practitioner Guide](implementation-practitioner-guide-explorer.md) - Implementation guidance
- [Workshop Facilitator Guide](implementation-workshop-facilitator-guide-explorer.md) - Group assessment sessions

---

*This assessment tool should be used iteratively - score, improve, re-score until achieving desired resonance level.*
```

**End of Resonance Checker**

## Purpose Verification

✅ Template is practical and immediately usable  
✅ Uses all 4 patterns with clear criteria  
✅ Includes equity safeguards checklist  
✅ Provides specific improvement recommendations  
✅ Includes calibration with scored examples  
✅ Includes guidance on inter-rater reliability  
✅ Linter-compliant (required sections present)

## IMPLEMENTATION

Checker created at: `implementation-resonance-checker-explorer.md`

## Validation state

✅ **File created successfully**  
✅ **All required sections present** (Purpose, IMPLEMENTATION, Validation state)  
✅ **Backlinks to UNCERTAINTY v2 included**  
✅ **Ready for next artifact creation**

---

*Creating Practitioner Guide next. ..*
