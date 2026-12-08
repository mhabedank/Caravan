# Idea Intake: Usable RAM, largest contiguous block and arena estimate per board

- **Slug**: board-memory-figures
- **Created**: 2026-12-08
- **Source**: docs/roadmap.md, section v0.1, state `planned`, no spec
- **Type**: improvement

## Idea (as captured)

> Usable RAM, the largest contiguous block and an arena estimate per board, in place of whole-chip figures — v0.1, planned; the joint review of 2026-11-16; replaces the lower bounds `init` shows

(Roadmap row in `docs/roadmap.md`, v0.1 table; handed to the group session "Assess" by the session
"Release", released by the owner on 2026-12-08.)

## Restated

The board descriptions and `caravan init` currently show whole-chip memory figures as lower bounds. The idea is to record per board how much RAM is actually usable, the largest contiguous block, and an estimate of the tensor arena, and show those instead.

## Origin & Context

- **Raised by**: the joint review of 2026-11-16
- **Trigger**: `caravan init` shows memory per board beside the questions, today as lower bounds from whole-chip figures.

## Split

The order of 2026-12-08 named three separate matters, each with its own slug, branch and session
"Assess: <slug>":

- `init-edit-manifest`: editing an existing manifest with `caravan init`
- `own-board`: a board of one's own, described next to the manifest
- `board-memory-figures`: usable RAM, largest contiguous block and arena estimate per board

This intake covers only `board-memory-figures`.

## First-Glance Unknowns

- [NEEDS CLARIFICATION: where usable RAM and the largest block come from per board — vendor docs, linker scripts, board runs — and how each is labelled (Principle IV)]
- [NEEDS CLARIFICATION: how the arena estimate relates to the v0.2 `analyze` item ("the arena cannot be derived from the flatbuffer")]
- [NEEDS CLARIFICATION: does it touch a budget (Principle V) or the board description format]
- [NEEDS CLARIFICATION: which boards must be covered for v0.1]
