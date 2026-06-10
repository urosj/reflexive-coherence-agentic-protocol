# Protocol V3

This directory is the v3 protocol pickup layer.

Its purpose is not just to state the current protocol version, but to let an agent recover the accumulated reasoning and evidence behind that version before acting.

The protocol here should be read as a communication and coordination system for open probing, not as a strict compliance framework.

At the philosophical level, this protocol pocket implements the becoming loop described in `../Protocol-Becoming.md`.

Its practical core movement is:

`proposal -> action / implementation -> validation -> interpretation`

That loop is meant to keep participants self-involved in the evolving field while still preserving coherence and returnability.

Read as becoming:

- proposal orients;
- validation probes and pressures;
- implementation intervenes within the accepted boundary;
- interpretation classifies what actually appeared;
- retrospective and iteration records integrate the result.

For contested or structurally ambitious basins, `PH-3` is now the default hardening lens:

- identify candidate structural axes under pressure
- keep untested axes visible before closure
- use validations to state which axis is actually being checked
- use interpretation to say which axes survived, failed, or remain open

See:

- `../hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`

For basins that are explicitly about re-entry, compressed recovery, or structural portability, `PH-2` should also be active:

- name the source surface being tested
- keep the target pickup or portability claim visible
- use validations to say whether the result is a pass, a failure, or surface insufficiency
- use interpretation to record the current lower bound or the missing surface requirement

See:

- `../hardening/2026-03-12-PH-2-returnability-infrastructure.md`

## Template rule

When starting a new basin in `v3`, use the files under `templates/` directly.

Do not treat the protocol as something to clean up after semantic drafting is already mostly done.

`V3` is meant to be used during basin construction so the field stays recoverable while it grows.

Do not handcraft the initial basin surfaces from memory.

Minimum expectation:

- read `experiment-start-guide.md`
- copy the relevant templates
- only then customize the basin-local content
- run the linter before claiming the basin is initialized or complete

## Structural-completeness support

If you are having trouble keeping the basin structurally complete, do these explicitly:

- use `single-identity-weak` if genuine multi-identity chaining is not available at startup
- run `python3 implementation/src/protocol_lint.py <path-to-basin-root>` early, not only at the end
- keep proposal, implementation, validation, and interpretation artifacts under `artifact-space/`, not at the basin root
- record iteration notes consistently when structural moves happen instead of leaving them as afterthought cleanup
- if this basin family is using `rc-basins-cli`, prefer CLI mutation over manual structural edits to graph, index, fingerprint, and artifact placement
- prefer this identity sequence unless the basin gives you a reason not to:
  - framing or proposal: `Qingxu` or local framing identity
  - implementation or concretization: pragmatic identity
  - validation: a different identity than the previous step
  - interpretation: return to `Qingxu` or the synthesizing identity

Do not treat these as rigid laws. They are the safest default when full protocol execution starts slipping.

If your default work habit is:

- write the semantic content first
- structure it later

assume that habit will misread the protocol here. The structure is not an after-the-fact wrapper. It is the basin-maintenance layer that prevents large trees from becoming unrecoverable.

## Preferred structural support for large basin families

For multi-agent work on larger projects, prefer:

- `../../implementation/src/rc_basins_cli.py`

Use it as:

- structural mutation layer
- graph / index / fingerprint synchronization layer
- validation aid for graph-backed basin families

Do not treat it as mandatory for every small basin.

## Entry order

1. `README.md`
2. `../ProtocolGuide.md`
3. `../Protocol-Becoming.md`
4. `../Protocol-Experiments.md`
5. `protocol-fingerprint.json`
6. `entry-paths.md`
7. `v3-derivation.md`
8. `v3-evidence-map.md`
9. `rule-registry.json`
10. `divergence-budget-guidance.md`
11. `interpretation-guidance.md`
12. `identity-profiles.md`
13. `machine-readable-boundary.md`
14. `tension-guidance.md`
15. `protocol-context-pass.md`
16. `artifact-filename-convention.md`
17. `experiment-start-guide.md`
18. `templates/`
19. `bootstrap-v3.md`
20. `agent-protocol-instructions-v3.md`

## What each surface is for

- `README.md`: the v3 protocol-level entry surface
- `protocol-fingerprint.json`: the primary machine-readable pickup surface
- `entry-paths.md`: task-based reading paths into the protocol layer
- `v3-derivation.md`: how the first two experiments changed the protocol
- `v3-evidence-map.md`: where each important v3 rule came from
- `rule-registry.json`: explicit rule status plus evidence
- `promotion-criteria.md`: when experiment findings should count as reusable protocol
- `divergence-budget-guidance.md`: how local branch budgets should be grounded
- `interpretation-guidance.md`: why interpretation stays an aspect by default
- `identity-profiles.md`: optional identity tendency profiles
- `machine-readable-boundary.md`: what should stay JSON-like and what should stay markdown-first
- `tension-guidance.md`: what tension means and how discovered tensions should be handled
- `protocol-context-pass.md`: how to choose and record a lightweight versus full startup context pass
- `artifact-filename-convention.md`: how chain filenames should be derived and maintained
- `experiment-start-guide.md`: step-by-step protocol-level instructions for creating a new experiment basin
- `bootstrap-v3.md`: the current reusable rule layer
- `agent-protocol-instructions-v3.md`: how an agent should operate under that layer

## Source basins

Protocol v3 was derived from the first two experiment basins, then refined further by later basins:

- `../../experiments/2026-03-10-ExplorationProtocol/`
- `../../experiments/2026-03-10-ProtocolAutonomousProbe/`
- `../../experiments/2026-03-10-ProtocolV3PickupProbe/`
- `../../experiments/2026-03-10-ProtocolV3DeepProbe/`
- `../../experiments/2026-03-10-Tension/`
- `../../experiments/2026-03-10-ProtocolContextEngineProbe/`

Those basins remain the deeper evidence field. This directory exists so agents do not need to rediscover the shape of that field from scratch each time.

## Cross-pocket comparison

If you are deciding between `v3` and `v4-elegant`, read `../ProtocolGuide.md` first for the quick choice, then `../Protocol-Experiments.md` for the fuller experiment-backed tradeoffs.

If the likely path is to start here and later continue compactly, also read `../V3-to-V4-Transition.md`.

## What an agent should recover here before acting

- why the experiment directory is the primary basin
- why the protocol is a communication and coordination loop rather than a static instruction system
- how to re-enter the protocol through one compact machine-readable fingerprint
- why artifact species are link semantics and metadata, not the first directory split
- why `basin-fingerprint.json` is the main re-entry surface
- how task-based entry paths reduce pickup cost without deleting the deeper chain
- why proposals, implementations, validations, and interpretations are distinct
- why positive validation, not sign-off sections, carries acceptance
- why authorship separation matters and why self-validation is weaker evidence unless explicitly allowed
- why unresolved branching needs a locally grounded divergence budget rather than one unexplained number pair
- why interpretation is required when a concern resolves or a basin stops
- why interpretation remains an aspect by default
- why JSON is useful for compact envelopes but not a replacement for markdown reasoning
- where the machine-readable boundary should hold
- why tensions are discovered in use and retrospective rather than fully predicted in advance
- how to decide whether a tension should stay local or become protocol work
- how startup context rigor should scale with basin complexity
- why proposition-action-validation-interpretation is the main communicative cycle
- how chain filenames encode stable subjects and why that matters for returnability
- how to start a new experiment basin without inferring the structure from old runs
- why relation reconciliation and summary synchronization are explicit protocol duties
- how optional identity profiles make tendencies visible without rigid standardization
- how rule status and promotion criteria keep reusable protocol claims honest

## Use

If an agent needs the current reusable protocol with enough backstory to act coherently, this directory should be the first stop before entering a live experiment basin.
