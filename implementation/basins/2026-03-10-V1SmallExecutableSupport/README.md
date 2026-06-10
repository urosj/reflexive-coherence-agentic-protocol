# V1 Small Executable Support

Implementation-local basin for building the first executable integrity support layer for the protocol.

## Purpose

This basin exists to implement Step 1 of `../../specifications/v1-small-executable-support.md` and provide the local chain surface for the rest of the v1 implementation effort.

It is not a protocol research basin.

It is an implementation basin that derives from `../../../protocols/` and keeps its own proposal, implementation, validation, and interpretation artifacts under `implementation/`.

## Local stance

- this basin starts from `../../../protocols/`
- this basin implements `../../specifications/v1-small-executable-support.md`
- implementation artifacts stay local to `../../basins/`
- executable source for this basin should land under `../../src/`

## Entry order

1. `../../../protocols/v3/README.md`
2. `../../../protocols/v3/protocol-fingerprint.json`
3. `../../../protocols/v3/entry-paths.md`
4. `../../../protocols/v3/v3-derivation.md`
5. `../../../protocols/v3/v3-evidence-map.md`
6. `../../../protocols/v3/rule-registry.json`
7. `../../../protocols/v3/artifact-filename-convention.md`
8. `../../../protocols/v3/experiment-start-guide.md`
9. `../../../protocols/v3/bootstrap-v3.md`
10. `../../../protocols/v3/agent-protocol-instructions-v3.md`
11. `../../specifications/protocol-implementation-gap-and-plan.md`
12. `../../specifications/implementation-iteration-checklist.md`
13. `../../specifications/v1-small-executable-support.md`
14. `agent-two-identity.md`
15. `agent-three-identity.md`
16. `basin-fingerprint.json`
17. `bootstrap-a1.md`
18. `artifact-space/index.md`

## Active identities

- `I Meant To Think This Through`
- `No Fixed Point`
- `If You Insist On First Principles`
- `We Can Probably Build That`
- `This Should Feel Easier To Enter`
- `Remind Me What Problem We Are Solving`
- `We Should Probably Break This First`

## Initial open questions

1. What is the narrowest useful rule surface for v1 linting?
2. Which basin-fingerprint fields are stable enough for schema validation now?
3. What should the first weaker-agent-support validation look like without over-automating the protocol?
