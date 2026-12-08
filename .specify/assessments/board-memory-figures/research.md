# Idea Research: Usable RAM, largest contiguous block and arena estimate per board

- **Slug**: board-memory-figures
- **Created**: 2026-12-08
- **Evidence confidence (overall)**: medium — the problem is well documented inside the repository;
  the per-board figures that would replace today's are not yet sourced anywhere in it.

Every number below carries a provenance label (Principle IV): `measured` (on a named physical
board), `emulated`, `estimated` (derived analytically or read from a linker), or **source** for a
figure quoted from a data sheet, reference manual or review without being run here. Figures not
checked in this repository are marked `ASSUMPTION` or `[UNVERIFIED]`.

## Users & Demand

- The joint review of 2026-11-16 (three reviewers: data scientist, CLI/TUI designer, firmware
  developer) names the memory model as one of two unsound foundations: "compares lower bounds
  against whole-chip figures no firmware ever gets, so a pass looks much safer than it is" —
  [source: `specs/013-guided-manifest-setup/review-2026-11-16.md` §1, finding A5] (confidence: high,
  cited)
- All three reviewers agreed to fix the memory model *before* `init` ships (§1, §5 decision 1);
  the owner placed this item on the v0.1 roadmap — [source: `docs/roadmap.md` v0.1 table, row
  "Usable RAM, …"] (confidence: high, cited)
- Feature 013 (`caravan init`) shipped its memory panel with lower bounds and listed "the honest
  memory model (usable RAM, contiguous block, arena estimate)" as explicitly not in that feature —
  [source: `specs/013-guided-manifest-setup/tasks.md` l. 377] (confidence: high, cited)
- No external user has asked; the demand is the owner's and the reviewers'. Users are the
  firmware-minded author choosing a board in `init` and the CI that relies on `build`'s fit check
  — ASSUMPTION (confidence: medium)

## Prior Art

**Inside Caravan**

- **The fit check** (`src/caravan/targets/fit.py`, feature 006): a flash floor (weights at the
  stated quantization) and a RAM floor (largest in+out of a counted layer, or all inputs together),
  compared with `ram_kb` / `flash_kb` of each board. It fails the run before training only when a
  floor exceeds the board's figure, and records its figures as `estimated` with "a pass is not a
  fit claim". [source: `fit.py` docstring and `NOT_A_FIT_CLAIM`] (high, cited)
- **The `init` memory panel** (`src/caravan/init/memory.py`) calls the same functions, prints
  `≥ floor of board-figure` with a bar and the label "lower bounds, estimated before building;
  caravan build checks them again". [source: `memory.py` `LABEL`, `panel()`] (high, cited)
- **The export's computed floor** (`src/caravan/export/memory.py`): `peak_live` over tensor
  lifetimes from the converted flatbuffer, a lower bound on the arena; `read_write_total`, an upper
  bound on the tensor area but not on the arena (scratch buffers missing). Specs 004 R2 records the
  first, wrong design. [source: module docstring] (high, cited). The review notes these lifetimes
  are what a greedy-planner replica would start from (§4 P2).
- **Prior-art note C1** (2026-10-22): the tensor arena cannot be computed from the flatbuffer;
  TFLM's `arena_used_bytes()` omits scratch buffers and the planner's temporary memory, so even the
  runtime's own report can be smaller than the smallest arena that works; the documented sizing
  method is empirical; 16-byte alignment. [source: `docs/research/2026-10-22-prior-art-learnings.md`
  C1, citing tflite-micro issue #890] (high, cited)
- **The v0.2 `analyze` item** carries exactly this limit in its note: "the arena cannot be derived
  from the flatbuffer; see the prior-art note, C1". [source: `docs/roadmap.md` v0.2 table] (high,
  cited)
- **The review's proposal P2** is a ready concept: board schema gains `ram_usable_kb`,
  `largest_contiguous_ram_kb`, `app_flash_kb` and runtime figures, each sourced; the fit check uses
  them; an arena estimate from a greedy-planner replica plus overheads, shown as a range
  "floor … estimate"; "Done: the VWW-96-on-s32k144 case is refused or flagged; every figure
  labelled `estimated`". The panel sketch in §3.8 is marked by the review itself as illustrative.
  [source: review §3.8, §4 P2] (high, cited)

**Elsewhere** (not fetched; see Sources)

- Vendor tools report per-region and per-pool memory rather than chip totals (ST's X-CUBE-AI
  analysis report, Edge Impulse's EON RAM/flash estimates per target) — ASSUMPTION from general
  knowledge, `[UNVERIFIED — fetch skipped]` (confidence: medium)

## Market & Context

- What an author copes with today: read the linker's region usage after a firmware build, or run
  the board and read `arena: used …` (tutorial part 3), then hand-set `kArenaBytes`.
  [source: `docs/intro/tutorial03.md` l. 82, 115, 139] (high, cited)
- Cost of doing nothing: `init` and `build` keep passing models that cannot run on the chosen board;
  the author learns this only at the firmware link or on the board. The review's worked case:
  MobileNetV1-0.25 at 96×96×3 gets a RAM floor of 55,296 B (`estimated`, run through `fit.floors`
  by the reviewer) and "passes" the s32k144, where it cannot run. [source: review A6] (high, cited)

## Data & Constraints

**What the board files say today** (all `source`, as stated in the files)

| Board | `ram_kb` | Its stated source | What firmware actually gets |
|---|---|---|---|
| esp32 | 520 | "data sheet, internal SRAM" | 327,680 B DRAM in the linker output of the tutorial's firmware (`estimated`, linker figure, labelled so in tutorial03 l. 82–86). Statically allocated DRAM on the classic ESP32 is limited to about 160 KB, the rest of the ~320 KB only as heap — ASSUMPTION from ESP-IDF's memory-types guide, `[UNVERIFIED — fetch skipped]` (confidence: medium) |
| stm32h743 | 1024 | "RM0433, system RAM map" | split across regions: AXI SRAM 512 KB, SRAM1–3 288 KB, SRAM4 64 KB, DTCM 128 KB, ITCM 64 KB (+ backup) — ASSUMPTION from RM0433 memory map, `[UNVERIFIED]` (medium). A default CubeIDE linker script places `.bss` in DTCM (128 KB) — ASSUMPTION (low). The largest contiguous block is therefore at most 512 KB, and possibly 128 KB with the default script. |
| s32k144 | 64 | "data sheet, SRAM; the 4 KB FlexRAM is excluded" | SRAM_L 32 KB + SRAM_U 28 KB, per the review, which marks this split itself as not verified (§7). 32 + 28 = 60 ≠ 64: the file and the review disagree by 4 KB. [source: review §7] (low) |

- **Flash has the same gap.** The esp32 file states 4,096 KB (the module's flash); the tutorial's
  firmware links into an application partition of 1,048,576 B (`estimated`, linker figure,
  tutorial03 l. 83). The review asks for `app_flash_kb` beside the RAM figures (P2). The roadmap row
  names only RAM. [source] (high, cited)
- **Documentation contradicts the files**: `docs/ref/boards.md` l. 81 defines `ram_kb` as "The RAM
  available to firmware", while every board file cites the chip total. [source] (high, cited)
- **The arena must be one contiguous buffer**: TFLM takes one `uint8_t*` arena; the shipped firmware
  allocates it statically, `alignas(16) uint8_t g_arena[48 * 1024]`, in `.bss`.
  [source: `examples/esp32/src/main.cc` l. 45–46; same in `examples/lora32`] (high, cited). So the
  ESP32 static-DRAM limit, not 520 KB, bounds the arena for Caravan's own skeleton.
- **No `measured` figure exists yet**: `docs/ref/board-runs/index.md` lists no records. The
  tutorial's `arena: used 10816 of 49152 bytes (measured, esp32)` is example output, which the
  review asks to mark as such (§4, "cheap, do now"). [source] (high, cited). Any arena estimate
  therefore has nothing to be calibrated against today (prior-art note: the estimator "only gets
  calibrated" by comparing emulated and measured runs).
- **Readers of `ram_kb` / `flash_kb`**: `targets/fit.py` (the gate), `init/memory.py` and
  `init/session.py` (the panel and the board question), `cli/listing.py` (`caravan boards`).
  [source: grep over `src/`] (high, cited)

**Constitutional constraints**

- **Principle IV**: every figure labelled; a usable-RAM figure read from a linker script or vendor
  guide is a board *description* value with a source, while the arena estimate is `estimated`, and
  only a board run makes anything `measured`. (high, cited)
- **Principle V**: the pre-training check may only use figures that bound the need *from below*,
  and fails only when such a floor exceeds what a board offers. An arena *estimate* (planner
  replica + overheads) is not a floor, so it must not fail the gate; it may only be shown. Comparing
  floors with a *smaller* board figure (usable, largest block) keeps the check honest only if that
  board figure is itself an upper bound on what any reasonable firmware gets — otherwise a refusal
  would claim "no training can make that model fit" falsely. (high, cited: constitution §V)
- **Principle VII**: a board description carries every value the analysis reads, each with a
  source. New fields fit this principle; making them required changes every board file, including
  boards of one's own (sister matter `own-board`). (high, cited)
- **Principle VIII**: the export documents a computed floor and must not present it as the figure a
  target requires; the required figure comes from emulated verification. An estimate shown next to
  the floor must not read as that required figure either. (high, cited)
- **Principle IX**: the board description is not the manifest; adding board fields needs no new
  `caravan/vX.Y`. The run report's fit-check record changes shape (allowed before 1.0 with a note).
  (medium, inference from constitution §IX)
- **Principle XII**: no new verb is needed if the figures live in `boards`, `init` and `build`.
  (medium, inference)

## Evidence Against the Idea

- **Usable RAM is not a board fact.** It depends on the toolchain, the linker script, the SDK
  configuration (ESP-IDF's Bluetooth/Wi-Fi reservations, cache settings) and where the firmware
  places the arena (static vs heap, which region on the H7). A single `ram_usable_kb` per board
  quietly fixes one firmware configuration and calls it the board. — [source: the differences in
  Data & Constraints; ASSUMPTION for the configuration effects] (medium)
- **The arena estimate overlaps v0.2 `analyze`.** The roadmap already plans per-layer activation
  memory and a latency estimate for v0.2 and records that the arena cannot be derived from the
  flatbuffer. A planner replica in v0.1 either duplicates that item or pre-empts it, and before
  training `init` has only layer records, not a converted graph, so the replica would run on
  `export/memory.py`'s lifetimes after conversion, not in `init`. — [source: roadmap v0.2;
  `init/memory.py` works from `LayerRecord`s] (high)
- **Nothing to calibrate against.** With zero board-run records, an arena estimate's error is
  unknown; the prior-art note says the estimator is only calibrated by emulated vs measured
  comparison. — [source: board-runs index; prior-art note] (high)
- **The sources are not in reach of this repository yet.** Each new figure needs a citation a reader
  can check (Principle VII). The review lists the S32K144 split and TFLM overhead sizes as unverified
  (§7). Sourcing is part of the work, not a given. — [source: review §7] (high)
- **Small user base.** Three registered boards, one on the bench; the gain is concentrated on the
  s32k144 and the esp32. — [source: `src/caravan/targets/boards/`] (high)

## Gaps & Open Questions

- [NEEDS CLARIFICATION: for each board, which firmware configuration defines "usable" — Caravan's
  own skeleton (`examples/esp32`, static arena in `.bss`) or the vendor default — and whether a
  board file may cite a linker script as its source]
- [NEEDS CLARIFICATION: S32K144 SRAM split — 64 KB in the board file vs 32 + 28 KB in the review;
  needs the reference manual]
- [NEEDS CLARIFICATION: STM32H743 — whether the default linker places `.bss` in DTCM (128 KB) or
  AXI SRAM (512 KB)]
- [NEEDS CLARIFICATION: ESP32 static DRAM limit (~160 KB) — confirm against ESP-IDF's memory-types
  guide for the IDF version the examples pin]
- [NEEDS CLARIFICATION: whether the arena estimate belongs here (v0.1) or with v0.2 `analyze`; the
  roadmap row and the v0.2 note pull in different directions]
- [NEEDS CLARIFICATION: TFLM overhead sizes (interpreter, allocator bookkeeping, scratch) — any
  figure is `estimated` until a board run]
- [NEEDS CLARIFICATION: which boards v0.1 must cover — the three registered, or also `lora32`,
  whose firmware exists in `examples/` but which has no board file]

## Sources

All repository files read in this checkout (branch `claude/assess-board-memory-figures`, merged
with `main` at 73a2873):

- `specs/013-guided-manifest-setup/review-2026-11-16.md` (local)
- `specs/013-guided-manifest-setup/tasks.md` (local)
- `docs/roadmap.md` (local)
- `docs/research/2026-10-22-prior-art-learnings.md` (local)
- `docs/intro/tutorial03.md`, `docs/ref/boards.md`, `docs/ref/compatibility.md`,
  `docs/ref/board-runs/index.md` (local)
- `src/caravan/targets/fit.py`, `src/caravan/targets/schema.py`,
  `src/caravan/targets/boards/*.yaml`, `src/caravan/init/memory.py`,
  `src/caravan/export/memory.py`, `examples/esp32/` (local)
- `.specify/memory/constitution.md` (local)
- ESP-IDF memory-types guide, ST RM0433, NXP S32K1xx reference manual — hosts `docs.espressif.com`,
  `st.com`, `nxp.com`; policy: not allowlisted, automated run → `[UNVERIFIED — fetch skipped]`
