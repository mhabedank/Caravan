# Problem Definition: Board memory figures that firmware actually gets

- **Slug**: board-memory-figures
- **Created**: 2026-12-08
- **Inputs used**: intake.md, research.md

## Problem Statement

When an author picks a board in `caravan init`, or `caravan build` checks a model before training,
Caravan compares the model's memory floors with the chip's total RAM (esp32 520 KB, stm32h743
1,024 KB, s32k144 64 KB — `source`: the board files), although firmware never gets that much and
the arena must fit one contiguous region. A model can therefore pass both checks and still not link
or not run on the board, and the author learns this only at the firmware build or on the bench.
This matters now because `init` puts these figures beside every board answer and v0.1 is the
release that ships `init`.

## Affected Users & Stakeholders

- **Users**: the model author choosing a board in `init` — reads "≥ 54 KB of 64 KB ✓" as "fits"
  (the review's concern, A5/A6); the firmware developer who receives the export and sizes
  `kArenaBytes`; CI that relies on `build`'s fit check failing early.
- **Stakeholders**: the owner — decides v0.1 scope and the constitution; the session "Release" —
  tracks the roadmap row; the sister matter `own-board` — its board file format must carry whatever
  fields this matter adds.

## Goals

- G1: The figure each board offers for RAM is what firmware can use for the arena, with a source a
  reader can check, not the silicon total.
- G2: A model whose RAM floor exceeds what a board can give the arena — the usable figure or the
  largest contiguous region — is refused before training, as the constitution already requires for
  floors (Principle V).
- G3: The author sees, beside the floor, how far the real need may lie above it, labelled
  `estimated`, without that range ever deciding a gate.
- G4: The board description stays the single place these figures live, so `init`, `build`,
  `caravan boards` and the docs cannot disagree.

## Non-Goals

- A `measured` arena: that comes only from a board run (`docs/ref/board-runs/`) and from emulation;
  this matter does not run boards.
- Per-layer activation memory, MACs and latency estimates: the v0.2 `analyze` item.
- Exact TFLM arena prediction; the prior-art note C1 says it cannot be derived from the flatbuffer.
- Choosing or recommending a board (the review rejects a board proposal, A10).
- The file format for a board of one's own (sister matter `own-board`); only the fields it must
  carry are in scope here.
- Firmware changes (where the skeleton places the arena), except as the configuration the figures
  are sourced against.

## Success Metrics

- M1: Every registered board file states a usable-RAM and a largest-contiguous-RAM figure with a
  checkable source (baseline: 0 of 3).
- M2: The review's case — MobileNetV1-0.25 at 96×96×3, RAM floor 55,296 B (`estimated`) — is
  refused or flagged on s32k144 by `build` and shown as not fitting in `init` (baseline: passes).
- M3: No figure shown by `init`, `build` or `caravan boards` lacks a provenance label, and no
  estimate decides a gate (baseline: holds today for floors; to be kept).
- M4: `docs/ref/boards.md` and the board files agree on what the RAM figure means (baseline: they
  contradict — "available to firmware" vs chip total).
- M5 (qualitative): when the first board run is recorded, its `measured` arena lies inside the
  shown "floor … estimate" range or the difference is reported (baseline: no board run exists).

## Cost of Inaction

`init` ships in v0.1 with bars that look like a fit verdict against figures no firmware gets. The
review's three reviewers called this the second of two unsound foundations and asked for it to be
fixed before `init` ships. Authors targeting the s32k144 or a statically allocated arena on the
esp32 get a pass from Caravan and a failure at link time or on the board; trust in every other
label Caravan prints suffers with it. The board reference keeps contradicting its own files.

## Open Questions

- [NEEDS CLARIFICATION: which firmware configuration "usable" is sourced against — Caravan's own
  skeleton (static arena in `.bss`) or the vendor default — and whether a linker script counts as a
  source]
- [NEEDS CLARIFICATION: the S32K144 SRAM split (64 KB in the file, 32 + 28 KB in the review)]
- [NEEDS CLARIFICATION: STM32H743 — default placement of `.bss` (DTCM 128 KB or AXI SRAM 512 KB)]
- [NEEDS CLARIFICATION: ESP32 static DRAM limit (~160 KB) for the pinned ESP-IDF version]
- [NEEDS CLARIFICATION: whether the arena estimate (G3) belongs to this v0.1 item or to v0.2
  `analyze`]
- [NEEDS CLARIFICATION: whether v0.1 covers only the three registered boards]
