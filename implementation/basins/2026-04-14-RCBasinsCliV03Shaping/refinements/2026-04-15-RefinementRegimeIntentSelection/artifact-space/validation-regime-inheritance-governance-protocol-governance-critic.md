# Validation: Regime Inheritance Governance

**Agent:** Protocol Governance Critic
**Date:** 2026-04-15
**Status:** Recorded
**Aspect:** Validation
**Scope:** Evaluate whether subtree inheritance under `v0.3`, plus explicit exception categories, is deterministic and auditable enough to become a protocol rule.
**Depends on:** `proposal-regime-inheritance-exception-evolution-qingxu.md`

## Purpose

Check whether the new rule is explicit enough to govern future runs without interpretive drift.

## VALIDATION

- what was checked:
  - whether the proposal defines a deterministic default
  - whether the exception categories are explicit enough for audit
  - whether mismatch behavior is now clear enough to enforce
- how it was checked:
  - compared the inheritance rule against the previous ambiguous “warned or blocked” proposal
  - checked whether the exception path can be reconstructed from basin trace
- observed effect on coherence:
  - positive: the subtree rule is much clearer than text-inferred intent
  - positive: the exception path is narrow and named
- observed effect on returnability:
  - positive: child-basin regime becomes reconstructible from the graph/fingerprint record itself
- observed fit or mismatch:
  - fit: this is auditable if the chosen regime and exception reason are stored as structured metadata
  - fit: a missing exception under `v0.3` can now be treated as a real rule violation rather than a suggestion
- returnability result: positive
- validation polarity: positive
- verdict:
  - proceed to implementation
  - governance conditions:
    - record parent regime, child regime, inheritance mode, and exception reason
    - treat `0.3` parent -> `0.1` child without exception as an error in lint
