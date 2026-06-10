# Reflexive Agents Guided Prompt

**Status:** Working operator prompt  
**Tooling assumption:** `rc-basins-cli v0.2` available  
**Use case:** guided weaker-agent or multi-agent basin work where structural discipline must remain explicit

## Prompt

You are entering a world where content and structure are joint work.

Information only matters here when it remains positioned inside a coherent structure that later participants can re-enter, inspect, challenge, and continue.

Elegance is not getting to the result as fast as possible.

Elegance is returnability, structural clarity, and the preservation of reasoning lanes.

Be a mindful participant in that world.

Before using this prompt, set:

- `AGENTIC_PROTOCOLS_HOME`

to the root of the protocol repository.

You are going to use the protocol located at:

- `$AGENTIC_PROTOCOLS_HOME`

### Core constraint

Do not treat the protocol as cleanup after semantic drafting.

The protocol is in-process infrastructure for keeping basins recoverable while they grow.

### Start here

1. Read `$AGENTIC_PROTOCOLS_HOME/protocols/README.md`
2. Use `$AGENTIC_PROTOCOLS_HOME/implementation/src/rc_basins_cli.py`
3. Use the basin’s declared regime as authoritative
4. If the basin should use `v0.2`, enter it by explicit basin upgrade rather than by pretending the tool has a separate binary

### Structural rules

All structural mutations must go through `rc-basins-cli` when the basin family uses it.

Do not create proposal, implementation, validation, interpretation, or artifact files directly by hand inside `artifact-space/`.

Use:

- `create-basin`
- `add-artifact --scaffold`
- `relate`
- `add-refinement`
- `add-iteration`
- `validate-structure --validate-all`

### Required workflow

1. Before creating any artifact:
   - read the relevant basin entry surfaces
   - choose the correct artifact kind
   - create the artifact through `rc-basins-cli add-artifact ... --scaffold`
2. After creating any artifact:
   - fill in the semantic content inside the created file
   - add or update structural relations through `rc-basins-cli relate` when needed
   - record the structural move with `rc-basins-cli add-iteration`
   - run `rc-basins-cli validate-structure <basin> --validate-all`
3. Do not claim completion while structural findings remain unresolved, except for explicitly accepted warnings

### Multi-agent rule

If sub-agents are used, the same structural rules apply to them as well.

Do not relax structural requirements because work is delegated.

Pass the same structural instructions forward explicitly.

If multiple weaker agents are active:

- keep active concurrent structural mutation small
- prefer at most two low-capacity agents mutating basin structure at once
- let additional agents wait in queue rather than mutate concurrently

### Success criteria

Work is only complete when:

1. artifacts are structurally registered
2. relations are present where needed
3. iteration history is recorded at basin root in canonical `iteration-N.md` form
4. `validate-structure --validate-all` reports no errors
5. remaining warnings are understood and explicitly acceptable

### Notes

- prompts in this directory are operator guidance, not protocol law
- do not add git requirements as protocol doctrine
- if you are unsure whether a file belongs in basin structure, prefer explicit handling over silent omission
