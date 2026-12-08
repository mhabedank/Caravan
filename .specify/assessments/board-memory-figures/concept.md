# Concept: Board memory figures that firmware actually gets

- **Slug**: board-memory-figures
- **Created**: 2026-12-08
- **Recommended option**: A — Sourced usable figures, floors against them

## Options

### Option A — Sourced usable figures, floors against them

- **Sketch**: Each board description gains, beside the chip totals it keeps, the RAM firmware can
  use, the largest contiguous RAM region the arena can sit in, and the flash an application can
  occupy — each with its own source, stated against a named firmware configuration (Caravan's own
  skeleton where one exists). The fit check before training compares the existing floors with these
  figures instead of the chip totals, so a floor above the largest contiguous region refuses the run.
  `init`'s panel, `build`'s report and `caravan boards` show "floor ≥ x of usable y (largest block
  z)" with the source; the panel's label says the floor is a lower bound and that the arena the
  board needs is established by emulation or a board run. `docs/ref/boards.md` defines each figure.
  No arena estimate is computed.
- **Appetite**: small (days) — three board files, schema fields and rule S-1, one comparison in
  `fit.py`, two display sites, one reference page. The sourcing work dominates.
- **Trade-offs**: wins — closes A5 and the review's worked case (55,296 B floor against a
  largest block of about 28–32 KB on s32k144 is refused, `estimated` / `source`) with arithmetic
  Caravan already trusts; no new estimate whose error is unknown; stays within Principles IV, V and
  VIII without new reasoning. Sacrifices — A6 stays half-open: a model with a small floor and a
  large real arena still passes; the author still sees no upper end.
- **Rabbit holes**: (1) "usable" depends on the firmware configuration — the figure must be stated
  against one configuration, and the gate must use a figure no reasonable configuration exceeds, or a
  refusal would be untrue (Principle V); (2) sourcing figures from reference manuals and linker
  scripts that are not in this repository; (3) required vs optional fields — making them required
  touches every board file, including boards of one's own (`own-board`).

### Option B — A, plus an arena estimate range

- **Sketch**: Everything in A, and after conversion a greedy-planner replica over the tensor
  lifetimes `export/memory.py` already reads, plus stated runtime overheads (interpreter, allocator
  bookkeeping, scratch, alignment), gives an upper figure. `build` and the export show the arena as a
  range "floor … estimate", labelled `estimated`, against the largest block; it never decides a gate.
  `init` shows only the floor, because before training it has layer records, not a graph.
- **Appetite**: medium (weeks)
- **Trade-offs**: wins — the author sees an upper end, which is what the review's panel sketch asks
  for (§3.8); closes more of A6. Sacrifices — the estimate's error is unknown until a board run
  exists (none does); C1 says the runtime's own figure under-counts, so the replica has no reference
  to be checked against; it builds part of v0.2 `analyze` ahead of that item and of its per-layer
  table; overhead constants for TFLM need sources the review lists as unverified (§7).
- **Rabbit holes**: replicating TFLM's planner faithfully (offline-planned buffers, scratch buffers
  per kernel and per accelerated library — CMSIS-NN and ESP-NN differ); the temptation to let the
  estimate gate; presenting it next to the floor so that it reads as the required figure
  (Principle VIII forbids).

### Option C — Relabel only

- **Sketch**: Keep the chip totals; correct `docs/ref/boards.md` to say "chip total", change the
  panel's "of 64 KB" to "of 64 KB on the chip", and warn that firmware gets less.
- **Appetite**: small (hours)
- **Trade-offs**: wins — honest wording at almost no cost. Sacrifices — the gate still passes the
  review's case; `init` still shows bars against figures no firmware gets; the roadmap item is not
  delivered.
- **Rabbit holes**: none; that is its appeal and its weakness.

## Recommendation

**Option A.** It meets G1, G2 and G4 and metrics M1–M4 with the arithmetic Caravan already trusts,
and it makes the gate stricter only where the board figure is itself sourced, which Principle V
requires. G3 (an upper end) is the part with no calibration data: no board run exists, and the
roadmap's own v0.2 `analyze` item states that the arena cannot be derived from the flatbuffer. The
arena estimate is better built there, with the per-layer table, and calibrated against the first
board runs. Moving it is a roadmap change; the session "Release" appends the line if the owner
agrees. If the owner wants the estimate in v0.1 regardless, Option B is the path, at medium appetite.

## Out of Scope (for the recommended option)

- An arena estimate or any upper figure (moved to v0.2 `analyze`, pending the owner).
- `measured` and `emulated` figures; board runs.
- Per-layer activation memory, MACs, latency.
- The location and loading of a board file next to the manifest (`own-board`).
- Changes to the firmware skeletons, beyond naming the configuration the figures are sourced
  against.
- New verbs.

## Assumptions to Validate

- A per-board "largest contiguous RAM" can be sourced so that it bounds what *any* reasonable
  firmware gives the arena (needed for a refusal to be true); otherwise the gate keeps comparing
  against the usable total and the largest block is shown only.
- S32K144: SRAM_L and SRAM_U are separate regions of about 32 and 28 KB (review §7, unverified).
- ESP32: statically allocated DRAM is limited to about 160 KB on the classic ESP32 (ESP-IDF
  memory-types guide, not fetched).
- STM32H743: the largest single region is AXI SRAM at 512 KB.
- Changing the board file schema needs no manifest version (Principle IX) — only a run-report note.
- Making the new fields required is acceptable for the three registered boards and for `own-board`.
