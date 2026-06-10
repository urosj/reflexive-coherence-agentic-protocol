# Protocol V4 Elegant

This pocket is the compact-communication fork of the protocol.

It keeps the same reflexive-coherence goal as `../v3/`, but changes the communication regime:

- artifact bodies stay compact
- local meaning remains in the body
- mechanical maintenance moves toward basin-level support surfaces
- sidecars are rare and bounded, not default

At the philosophical level, this protocol pocket implements the becoming loop described in `../Protocol-Becoming.md`.

Its practical core movement remains:

`proposal -> implementation -> validation -> interpretation`

The difference is where context is carried.

Compact does not mean structurally optional.

V4 still requires:

- valid chain filenames
- response maintenance
- visible target and response links
- `Validation state` sections in proposal and implementation artifacts
- synchronized basin support surfaces
- a structural verification pass before the basin is treated as complete

When the basin is using `PH-3`, v4 should carry it compactly:

- keep `tested axes` visible
- keep `untested axes` visible when they still matter
- note major structural incompatibility when that is what a validation established

See:

- `../hardening/2026-03-12-PH-3-orthogonal-structural-pressure.md`

When the basin is using `PH-2`, v4 should also carry it compactly:

- keep the tested source surface visible
- keep the target pickup or portability claim visible
- keep the result visible as pass, failure, or surface insufficiency

See:

- `../hardening/2026-03-12-PH-2-returnability-infrastructure.md`

## Template rule

When starting a new basin in `v4-elegant`, use the files under `templates/` directly.

Do not infer the compact artifact shape from older basins or from memory.

Minimum expectation:

- read `experiment-start-guide.md`
- copy the relevant templates
- only then customize the basin-local content
- run the linter before claiming the basin is initialized or complete

## Structural-completeness support

If you are having trouble keeping the basin structurally complete in compact mode, do these explicitly:

- prefer `multi-identity-default`, but use `single-identity-weak` honestly if compact work is still solo
- run `python3 implementation/src/protocol_lint.py <path-to-basin-root>` early, not only at the end
- if you need heavier explanation before the first chain is stable, fall back to `../v3/` instead of improvising a half-heavy v4 shape
- keep proposal, implementation, validation, and interpretation artifacts under `artifact-space/`, not at the basin root
- keep iteration notes current when structural moves happen; compact mode is not permission to stop recording basin progression
- if this basin family is using `rc-basins-cli`, prefer CLI mutation over manual structural edits so compact support surfaces stay synchronized

## Preferred structural support for large basin families

For multi-agent work on larger compact basin families, prefer:

- `../../implementation/src/rc_basins_cli.py`

This is the current preferred structural interaction layer when compact communication still needs reliable synchronized support surfaces.

## Optimized for

- lower artifact noise
- faster human re-entry
- compact multi-agent communication
- explicit separation between human-authored meaning and mechanical upkeep

## Not optimized for

- maximum inline explicitness
- every artifact narrating its full relation and status geometry
- early protocol engine automation

It is also not optimized for agents that treat compactness as permission to omit protocol structure.

## Entry order

1. `README.md`
2. `../ProtocolGuide.md`
3. `../Protocol-Becoming.md`
4. `../Protocol-Experiments.md`
5. `protocol-fingerprint.json`
6. `entry-paths.md`
7. `v4-elegant-derivation.md`
8. `v4-elegant-evidence-map.md`
9. `rule-registry.json`
10. `bootstrap-v4-elegant.md`
11. `agent-protocol-instructions-v4-elegant.md`
12. `experiment-start-guide.md`
13. `templates/`

## Source basins

- `../../experiments/2026-03-12-CommunicationElegance/`
- `../../experiments/2026-03-12-CommunicationEleganceLiveProbe/`
- `../../experiments/2026-03-12-CommunicationEleganceStressProbe/`

## Relationship to v3

Use `../v3/` when you want the heavier explicit protocol.

Use this pocket when you accept these additional claims:

- validation can be smaller if it still carries evidence and uncertainty
- bodies do not need to expose full relation maintenance
- support surfaces can carry backlinks, reconciliation, and status propagation more cleanly than the body

This is a fork, not a replacement.

If you are deciding between the two pockets, read `../ProtocolGuide.md` first for the short recommendation, then `../Protocol-Experiments.md` if you need the fuller evidence.

If this pocket is being entered as the compact continuation of an earlier `v3` basin, read `../V3-to-V4-Transition.md` first.

## Startup assets

The main startup assets when you are having trouble keeping compact basins structurally complete are:

- `experiment-start-guide.md`
- `templates/experiment-readme.template.md`
- `templates/experiment-bootstrap.template.md`
- `templates/basin-fingerprint.template.json`
- `templates/local-index.template.md`
- `templates/context-pass-record.template.json`
- `templates/agent-two-identity.template.md`
- `templates/agent-three-identity.template.md`
- `templates/agent-self-identity.template.md`
