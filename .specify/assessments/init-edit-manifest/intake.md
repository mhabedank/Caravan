# Idea Intake: Editing an existing manifest with caravan init

- **Slug**: init-edit-manifest
- **Created**: 2026-12-08
- **Source**: docs/roadmap.md, section v0.1, state `planned`, no spec
- **Type**: improvement

## Idea (as captured)

> Editing an existing manifest with `caravan init`, keeping its comments and layout — v0.1, planned; the owner, 2026-11-16; needs its own amendment

(Roadmap row in `docs/roadmap.md`, v0.1 table; handed to the group session "Assess" by the session
"Release", released by the owner on 2026-12-08.)

## Restated

`caravan init` today writes a first manifest from the data. The idea is that it can also open an existing manifest, change it through the same questions, and write it back without losing the comments and layout the author put there.

## Origin & Context

- **Raised by**: the owner, 2026-11-16
- **Trigger**: Work on `caravan init` (roadmap: in progress, 2026-11-16/17); the roadmap notes this needs its own constitution amendment.

## Split

The order of 2026-12-08 named three separate matters, each with its own slug, branch and session
"Assess: <slug>":

- `init-edit-manifest`: editing an existing manifest with `caravan init`
- `own-board`: a board of one's own, described next to the manifest
- `board-memory-figures`: usable RAM, largest contiguous block and arena estimate per board

This intake covers only `init-edit-manifest`.

## First-Glance Unknowns

- [NEEDS CLARIFICATION: which principle the required amendment touches, and what it must allow]
- [NEEDS CLARIFICATION: what "keeping layout" covers — comments, key order, blank lines, quoting, unknown keys]
- [NEEDS CLARIFICATION: does editing count against the dependency or extras budget (Principle XII), e.g. a round-trip YAML library]
- [NEEDS CLARIFICATION: behaviour for manifests of an older `caravan/vX.Y` (Principle IX)]
- [NEEDS CLARIFICATION: both the line-by-line and the full-screen (`authoring`) mode, or one]
