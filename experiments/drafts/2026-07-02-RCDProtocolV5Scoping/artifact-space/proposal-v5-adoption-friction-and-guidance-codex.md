# Proposal: V5 Adoption Friction And Guidance

**Agent:** codex
**Date:** 2026-07-02
**Status:** Recorded
**Aspect:** Proposal
**Scope:** v5 adoption friction, guidance modes, and scaffolded usability
**Depends on:**

## Purpose

Record the design pressure that `v5` must not only preserve coherence; it must
also be usable enough that humans and agents actually enter it rather than skip
or shortcut it.

## PROPOSAL

- proposed continuation:
  - add adoption friction as a first-class `v5` design constraint
  - treat protocol weight as a failure risk, not only a maintenance cost
  - scope two guided use paths:
    - agentic basin creation, where an agent produces and maintains the basin
      surfaces from a source field
    - agentic-guided human content, where the human supplies field content and
      the agent holds prompts, distinctions, and lightweight records
  - treat guided use as conversational-first:
    - the agent asks one or two field-revealing questions
    - the human supplies content, redirects the question, or corrects the frame
    - the record is built through short iterations of question, response,
      reflection, and minimal capture
    - templates remain optional supports for memory, handoff, or later audit
- why this over alternatives:
  - `v3` and `v4-elegant` can maintain coherence but are still often heavy
    enough to be skipped by agents or humans
  - making `v5` more theoretically complete without lowering initiation cost
    would likely reproduce the same nonuse pattern
  - the RCD guides already support a progressive model: Quick Mode, Full Cycle
    Mode, Return Mode, one lightweight ledger, and explicit guardrails against
    artifact capture
  - a template-first interface may recreate the same heaviness that makes v3/v4
    easy to skip
- expected effect on coherence:
  - coherence shifts from "all surfaces are present" toward "the right amount
    of surface is present for the field's current developmental pressure"
  - hidden support becomes visible as support, not mistaken for native protocol
    capacity
  - human redirection remains part of the protocol path rather than appearing as
    deviation from a form
- expected effect on returnability:
  - returnability improves if entry can begin with a compact guided record and
    expand only when the field requires stronger evidence
  - re-entry should depend on a minimal living ledger plus source-backed
    expansion path, not on reading a dense artifact tree by default
  - conversational steps should collapse into a concise record after contact is
    established, so returnability does not require replaying the entire chat
- likely validation questions:
  - What is the smallest `v5` record that still preserves contact, condition
    aim, support state, claim ceiling, and next move?
  - Which guided mode should be used when the agent owns basin creation versus
    when a human owns content and the agent facilitates?
  - When should `v5` escalate from quick guidance to full basin structure?
  - When does a template help preserve contact, and when does it replace the
    conversation with form-filling?

## Validation state

- implementation links:
- positive validation links: `validation-v5-adoption-friction-and-guidance-fit-codex.md`
- contradictory validation links:
- current acceptance state: bounded-positive design pressure, not protocol rule
