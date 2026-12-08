# Decision: Board memory figures that firmware actually gets

- **Slug**: board-memory-figures
- **Decided**: 2026-12-08
- **Verdict**: go
- **Artifacts reviewed**: intake.md, research.md, problem.md, concept.md

## Scorecard

| Criterion | Rating | Justification |
|-----------|--------|---------------|
| Problem validity | strong | Three reviewers independently named the whole-chip comparison one of two unsound foundations (review A5, A6); the board reference contradicts the board files; the tutorial's own linker output shows 327,680 B DRAM (`estimated`, linker) against the 520 KB the file states. |
| Evidence strength | adequate | The problem rests on cited repository evidence and the reviewer's run of `fit.floors` (55,296 B on s32k144, `estimated`). The replacement figures are not yet sourced (S32K144 split, ESP32 static DRAM limit, H7 placement are `ASSUMPTION`); sourcing them is the first task of the feature, not a precondition for deciding to do it. |
| Value vs. inaction | strong | Without it, v0.1 ships `init` with bars against figures no firmware gets and a gate that passes models that cannot link; all three reviewers asked for the fix before `init` ships. |
| Feasibility / appetite | strong | Option A is small: new sourced fields, one comparison in `fit.py`, two display sites, one reference page; the floors and their method exist and are shared by `init` and `build`. |
| Strategic fit | strong | Implements Principle IV labelling and Principle V's floor gate more faithfully; Principle VII already demands sourced board values; no verb (XII), no manifest version (IX). It is a planned v0.1 roadmap row. |
| Risk posture | adequate | Known risks: a configuration-dependent "usable" figure could make a refusal untrue (mitigated by gating only on a sourced bound and showing the rest); the arena estimate is uncalibrated (mitigated by moving it to v0.2 `analyze`, pending the owner); board-format overlap with `own-board` (mitigated by naming the fields only). |

## Verdict & Rationale

**go**, with Option A. The problem is real, documented and asked for; evidence is adequate for the
problem and leaves only figure sourcing open, which is the feature's own work. Option A closes the
review's A5 and its worked case with arithmetic Caravan already trusts, and keeps every new figure
either `source`d board data or an `estimated` floor. The arena estimate in the roadmap row is the
uncalibrated part: no board run exists to check it against, and the v0.2 `analyze` item already
says the arena cannot be derived from the flatbuffer. The assessment recommends moving it to v0.2;
that is a roadmap change and the owner's call, carried forward as Q1. If the owner keeps it in v0.1,
Option B (medium appetite) is the path and the spec must state that the estimate never gates.

## If needs-clarification

Not applicable.

## If go — Handoff to `/speckit-specify`

- **Problem**: `caravan init` and `build`'s fit check compare a model's memory floors with chip
  totals (esp32 520 KB, stm32h743 1,024 KB, s32k144 64 KB RAM — `source`: board files) that
  firmware never gets, and ignore that the arena must fit one contiguous region, so models pass that
  cannot link or run.
- **Chosen approach**: Option A — every board description states, besides the chip totals, the
  usable RAM, the largest contiguous RAM region and the application flash, each with its own source
  and against a named firmware configuration; the fit check before training compares the existing
  floors with these; `init`'s panel, `build`'s report and `caravan boards` show them with their
  provenance; `docs/ref/boards.md` defines them.
- **In scope**: board schema fields and rule S-1 coverage for them; the three registered boards
  (esp32, stm32h743, s32k144) sourced; the comparison in `targets/fit.py`; `init/memory.py` panel,
  `init/session.py` board lines, `cli/listing.py`; run-report shape change with a note;
  `docs/ref/boards.md`, `docs/ref/compatibility.md` where it speaks of the floor.
- **Out of scope**: an arena estimate or any upper figure (pending Q1); `measured`/`emulated`
  figures and board runs; per-layer memory, MACs, latency (v0.2 `analyze`); where a board file of
  one's own lives (`own-board`); firmware skeleton changes; new verbs.
- **Success metrics**: M1 every registered board states usable RAM and largest contiguous RAM with
  a checkable source (baseline 0 of 3); M2 the review's case (MobileNetV1-0.25 at 96×96×3, RAM floor
  55,296 B `estimated`) is refused on s32k144 by `build` and shown as not fitting in `init`
  (baseline: passes); M3 no figure shown without a provenance label and no estimate decides a gate;
  M4 `docs/ref/boards.md` and the board files agree on what each figure means.
- **Carried-forward open questions**:
  - Q1 (owner): the arena estimate — move to v0.2 `analyze` (recommended; Release appends the
    roadmap line) or keep in v0.1 as Option B.
  - Q2: which firmware configuration each "usable" figure is stated against (Caravan's skeleton with
    a static arena in `.bss`, or the vendor default), and whether a linker script is an acceptable
    source.
  - Q3: whether the gate refuses on the largest contiguous region, which requires that figure to
    bound what any reasonable firmware gives the arena (Principle V), or only shows it.
  - Q4: the figures themselves — S32K144 SRAM_L/SRAM_U (64 KB in the file vs 32 + 28 KB in the
    review), ESP32 static DRAM limit (~160 KB, `ASSUMPTION`) for the pinned ESP-IDF, STM32H743
    `.bss` placement (DTCM 128 KB or AXI SRAM 512 KB).
  - Q5: required or optional fields — coordinate with the sister assessment `own-board`, whose
    board-of-one's-own must carry the same fields.
  - Q6: v0.1 covers the three registered boards only (`lora32` has firmware in `examples/` but no
    board file) — confirm.
