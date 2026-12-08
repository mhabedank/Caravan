# Idea Intake: A board of one's own, described next to the manifest

- **Slug**: own-board
- **Created**: 2026-12-08
- **Source**: docs/roadmap.md, section v0.1, state `planned`, no spec
- **Type**: new-capability

## Idea (as captured)

> A board of one's own, described next to the manifest — v0.1, planned; the joint review of 2026-11-16

(Roadmap row in `docs/roadmap.md`, v0.1 table; handed to the group session "Assess" by the session
"Release", released by the owner on 2026-12-08.)

## Restated

Users can target a board that Caravan does not ship, by describing it in a file next to their manifest instead of only choosing from the built-in boards.

## Origin & Context

- **Raised by**: the joint review of 2026-11-16
- **Trigger**: review §3.7 "My own board": adding a board today means editing the installed package
  (`targets/registry.py`); `init`'s optional question "a board of one's own" points to the how-to until
  amendment (b) of Principle XII is decided. Which board, if any, prompted it is not recorded.

## Split

The order of 2026-12-08 named three separate matters, each with its own slug, branch and session
"Assess: <slug>":

- `init-edit-manifest`: editing an existing manifest with `caravan init`
- `own-board`: a board of one's own, described next to the manifest
- `board-memory-figures`: usable RAM, largest contiguous block and arena estimate per board

This intake covers only `own-board`.

## Boundary with `board-memory-figures`

Recorded on 2026-12-08 by this child session; the sister session "Assess: board-memory-figures"
owns the other side.

- **`own-board`** decides *where* a board description may come from: a file next to the manifest,
  besides the boards Caravan ships, and what that means for validation, the stages, the cache,
  `init` and the reports.
- **`board-memory-figures`** decides *which memory figures* a board description carries (usable
  RAM, largest contiguous block, arena estimate) and how `init` shows them.
- A board of one's own uses the same schema as a shipped board, whatever that schema is. This
  assessment adds no memory field and judges none. The two meet only in
  `src/caravan/targets/schema.py`, so their specs must not change it in conflicting ways.

## First-Glance Unknowns

- [NEEDS CLARIFICATION: which fields a board description needs and whether it shares the format of the built-in board descriptions]
- [NEEDS CLARIFICATION: does it change the manifest contract (Principle IX), e.g. a field referring to the file]
- [NEEDS CLARIFICATION: how a self-described board is labelled against measured / emulated / estimated (Principle IV)]
- [NEEDS CLARIFICATION: relation to the v0.2 item "hardware requirement record, resolved against the board descriptions"]
- Interplay with `board-memory-figures`: settled by the boundary above. The figures are the sister's
  matter; a board of one's own carries whatever the shared schema requires.
