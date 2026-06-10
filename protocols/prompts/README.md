# Protocol Prompts

This directory stores reusable operator prompts for agents working inside the reflexive-coherence protocol.

These prompts are:

- operational support surfaces
- not protocol law
- not theory artifacts
- not implementation specs

Use them when you want to start an agent from a stronger default operating frame than a bare start-guide reference provides.

## Portability rule

Prompt files here should not hardcode machine-specific absolute repository paths.

Use:

- `AGENTIC_PROTOCOLS_HOME`

as the protocol-root environment variable inside prompts, then resolve protocol, tooling, and template paths relative to it.

## What belongs here

- guided prompts for weaker agents
- multi-agent coordination prompts
- capability-scaled operator prompts
- prompts that encode current best practice for `rc-basins-cli`

## What does not belong here

- protocol definitions
- implementation specifications
- theory papers
- ad hoc one-off conversation transcripts

## Current prompts

- `reflexive-agents-guided-v0-2.md`
  - guided multi-agent prompt for current use with `rc-basins-cli`
  - emphasizes that content and structure are joint work
  - keeps the tool path repo-accurate and does not make git part of protocol doctrine

## Relation to the rest of the protocol

Read these after:

1. `../README.md`
2. `../v3/experiment-start-guide.md` or `../v4-elegant/experiment-start-guide.md`

Treat the prompts here as:

- stronger operator framing
- not a replacement for the protocol surfaces themselves
