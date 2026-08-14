# Artifact: Root README Structural Consequences

**Agent:** Codex
**Date:** 2026-08-14
**Status:** Recorded
**Aspect:** Artifact
**Scope:** README structure derived from the pressure map before sibling comparison
**Depends on:** `proposal:proposal-root-readme-pressure-findings-codex`

## Purpose

Derive the candidate's major sections and delegated content from the surviving
distinctions. This is a structural consequence record, not candidate prose.

## Assumptions that fail

### One common tour

The current order assumes identity, justification, exclusions, routes,
repository map, working split, protocol status, history, usage, status, and
limits can form one useful progression. The cases show that no principal reader
needs that exact tour.

### Layer map as entry map

`protocols/`, `implementation/`, `experiments/`, and `theory/` are a sound
ownership split. They are not a sound first-decision sequence. Readers arrive
with intentions, not directory names.

### Repetition as status safety

Repeating V5, CLI, hardening, and selector status does not make the boundary
safer. It multiplies the number of surfaces that can drift and gives future work
prominence through repetition.

### Exhaustive derivation as returnability

The root's historical list was useful before `experiments/README.md` became a
curated evidence selector. Now it duplicates that authority and makes present
capability harder to recover.

### Human and agent routes as separate root instructions

The current human/agent section mostly repeats selector and CLI guidance. The
important difference is not species; it is current need, authority, and how
much support the participant requires.

## What survives

- the title `Reflexive Coherence Protocols`;
- the central problem of branching, disagreement, validation, coherence, and
  returnability;
- the proposal/implementation/validation/interpretation movement;
- a short explanation of a basin and why content plus structure matter;
- the four repository layers and their ownership split;
- explicit installed/current/experimental claim boundaries;
- the current limits on autonomous coordination;
- canonical theory provenance, related projects, conduct, citation, and
  licensing;
- direct links to Quick Start, First Pass, contributing, selector,
  implementation, experiments, and theory.

## Derived major sections

### 1. Identity and current boundary

- **Pressure:** first encounter, existing RC reader, installed capability.
- **Why root:** every reader must know what object they reached and what is
  actually usable.
- **Must accomplish:** name the repository as protocol research plus installed
  pockets, structural tooling, and evidence; define returnability in plain
  language; distinguish installed from next-horizon work.
- **Must not duplicate:** theory derivation, protocol choice details, or tool
  commands.

### 2. Choose by current need

- **Pressure:** entry, attention, smallest action, progressive disclosure.
- **Why root:** the first reader decision crosses all directory authorities.
- **Must accomplish:** provide one first link for quick orientation, protocol
  use, tooling, evidence, contribution, and deeper study; allow stopping.
- **Must not duplicate:** the linked guide's reading path or instructions.

### 3. How the repository works

- **Pressure:** identity, reflexivity, promotion, returnability.
- **Why root:** the artifact loop and basin are the common grammar connecting
  every route.
- **Must accomplish:** explain the loop, distinguish work from promotion, and
  show why structure remains part of the inquiry.
- **Must not duplicate:** templates, filenames, graph schema, or hardening
  procedures.

### 4. Surfaces and authority

- **Pressure:** authority, tooling, experiments, theory, local state.
- **Why root:** readers need to know where a later status check belongs.
- **Must accomplish:** map protocol guidance, implementation support, evidence,
  and theory to their owning indexes and state what the root only summarizes.
- **Must not duplicate:** those indexes' inventories.

### 5. What exists now, and what does not

- **Pressure:** installed capability, research status, future horizon,
  version-domain ambiguity, capability source.
- **Why root:** promotion errors happen before a reader reaches specialist
  documentation.
- **Must accomplish:** name protocol pockets `v3` and `v4-elegant` as installed;
  qualify CLI and linter versions by domain; place V5 once as
  implementation-authorized but uninstalled; bound guided versus autonomous
  capability and local evidence versus distributed ecology.
- **Must not duplicate:** V5 packet inventory, CLI feature lists, or the full
  limitations backlog.

### 6. Participation and independent continuation

- **Pressure:** participation, local state, attention.
- **Why root:** the repository's public identity now includes wider
  participation, but local admission remains a material boundary.
- **Must accomplish:** say that local contribution is one route, independent
  continuation is legitimate, and external work does not automatically create
  local state or response obligations.
- **Must not duplicate:** route-by-route contribution guidance or its state
  table.

### 7. Deeper context and project metadata

- **Pressure:** theory, deep research, no-action case.
- **Why root:** advanced readers need recoverable paths and every reader needs
  licensing/conduct metadata.
- **Must accomplish:** link derivation, canonical theory, speculative vision,
  related repositories, conduct, citation, and licenses.
- **Must not duplicate:** the derivation catalog or theory summaries.

## Content that should leave root

| Current root content | Better owner | Reason |
| --- | --- | --- |
| Individual derivation-basin catalog | `experiments/README.md` | It already distinguishes featured evidence, archives, and drafts. |
| CLI `v0.2`/`v0.3` feature and command detail | `implementation/README.md` and specifications | Tool capability is volatile and independently authoritative. |
| V5 visualization command | implementation utility guidance and the V5 basin | It is an inspection aid, not project identity or protocol maturity evidence. |
| Full protocol-pocket and hardening inventory | `protocols/README.md` and `protocols/hardening/README.md` | The selector owns current execution and hardening guidance. |
| Extended Arc/RCD derivation narrative | `Protocol-Becoming.md`, `theory/README.md`, and canonical theory | Theory must remain reachable without becoming mandatory onboarding. |
| Separate human and agent instruction lists | Quick Start and protocol start guides | Intent and support need are the operative distinctions. |
| Repeated status and limits summaries | Owning surfaces, with one root boundary block | Repetition increases drift and promotion risk. |

## Candidate shape before sibling comparison

```text
title + operational identity + one-line current boundary
choose by current need
how the basin loop works
surfaces and authority
what exists now / what remains bounded
participation and independent continuation
deeper context + project metadata
```

This structure is not committed to a target line count. It is committed to one
appearance per decision-relevant status and progressive delegation after that.

## Sibling comparison after local derivation

The participation surfaces of `geometric-reflexive-coherence`,
`graph-reflexive-coherence`, and `reflexive-coherence-agentic-ecology` were
inspected only after the local structure above was derived.

### Shared invariants

- local maintainers govern admission into each repository;
- independent continuation does not require convergence or permission;
- a pull request is one participation path, not the definition of research
  participation;
- external publication does not mutate another repository or create an
  obligation to notice, review, endorse, merge, rerun, or respond;
- provenance, evidence strength, and claim ceilings survive reinterpretation;
- classification, successful execution, and merge do not automatically create
  wider authority or promotion;
- structure should scale with the semantic and evidential risk of the change;
- same-steward cross-repository movement is not independent L2 uptake.

### Intentionally different local forms

- `geometric-reflexive-coherence` is papers-first. Its `basin/` preserves
  substantial direct theory formation, while stable papers remain the promoted
  surface.
- `graph-reflexive-coherence` has two direct lanes: substrate/runtime
  development and evidence experiments. Its README-facing needs emphasize
  tests, compatibility, native versus producer-mediated behavior, and explicit
  promotion into reusable PyGRC surfaces.
- `reflexive-coherence-agentic-ecology` explicitly does not use a basin as its
  default contribution surface. Its retained forms vary across papers,
  experiment tiers, Atlas synthesis, implementation decisions, promoted
  specifications, and reusable code.
- this Agentic Protocol repository uses a basin as the normal recoverable
  formation surface for substantive protocol, tooling, guidance, and contested
  claim changes. The repository is also the machinery by which those local
  formations are structured and checked.

### Consequence for this README

The shared invariants justify one short participation section, but they do not
justify copying sibling README or contribution structures. This root must do
something the siblings do not: distinguish installed protocol pockets from
protocol-development basins, connect those pockets to structural support
tooling, and make V5's authorized-but-uninstalled state impossible to confuse
with current execution guidance.

Synchronizing the sibling forms would erase a meaningful local distinction.
The candidate therefore retains the locally derived seven-part shape.
