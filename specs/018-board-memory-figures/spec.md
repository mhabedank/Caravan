# Feature Specification: Board memory figures that firmware actually gets

**Feature Branch**: `claude/018-board-memory-figures`

**Created**: 2026-12-08

**Status**: Draft

**Input**: Handoff from the assessment `board-memory-figures` (`.specify/assessments/board-memory-figures/decision.md`,
verdict **go**, Option A). Spec number 018 assigned by the session "Features".

> `caravan init` and `build`'s fit check compare a model's memory floors with chip totals (esp32
> 520 KB, stm32h743 1,024 KB, s32k144 64 KB RAM — `source`: the board files) that firmware never
> gets, and ignore that the arena must fit one contiguous region, so models pass that cannot link
> or run. Option A: every board description states, besides the chip totals, the usable RAM, the
> largest contiguous RAM region and the application flash, each with its own source and against a
> named firmware configuration; the fit check before training compares the existing floors with
> these; `init`'s panel, `build`'s report and `caravan boards` show them with their provenance;
> `docs/ref/boards.md` defines them.

## User Scenarios & Testing *(mandatory)*

### User Story 1 — `build` refuses a model the board cannot hold (Priority: P1)

An author declares a model for the s32k144 and runs `caravan build`. Before any training, the fit
check compares the model's working-memory floor with the RAM the board's firmware can actually give
the arena, not with the 64 KB of silicon. The review's case — MobileNetV1-0.25 at 96×96×3 with a
RAM floor of 55,296 B (`estimated`) — is refused, and the message names the board figure it was
compared with, that figure's value and its source.

**Why this priority**: It is the gate. Principle V requires a floor that exceeds a board to stop
the run; today the gate passes models that cannot link. Without this story the other two only
relabel a wrong comparison.

**Independent Test**: Run the fit check with the review's layer records against the three
registered boards; the s32k144 verdict is a refusal (rule F-1) that cites the board figure and its
source, and a model whose floor lies below every gating figure still passes.

**Acceptance Scenarios**:

1. **Given** a model whose RAM floor is 55,296 B and target `s32k144`, **When** the author runs
   `caravan build`, **Then** the run stops before training with rule F-1, naming `s32k144`, the
   floor (`estimated`), the board figure it exceeds, that figure's value and its source.
2. **Given** a model whose flash floor exceeds the board's application flash but not the chip's
   total flash, **When** the author runs `caravan build`, **Then** the run stops with rule F-1
   naming the application flash figure.
3. **Given** a model whose floors lie below every gating figure of every target, **When** the
   author runs `caravan build`, **Then** the fit check passes and its record in the run report lists,
   per board and resource, the floor, the board figure compared, its value and its source.
4. **Given** a model that exceeds two of three targets, **When** the author runs `caravan build`,
   **Then** one refusal names both boards and each failing resource.

---

### User Story 2 — `init` shows the figures firmware gets, and says when a model does not fit (Priority: P2)

An author picks a board and a template in `caravan init`. The memory panel shows the model's floors
against the board's usable RAM, its largest contiguous RAM region and its application flash, each
with its provenance. The panel's label says a floor is a lower bound and that the arena the board
needs is established by emulation or a board run. When a floor exceeds a gating figure, the panel
shows the model as not fitting that board, exactly as `build` would refuse it.

**Why this priority**: `init` is where authors first read these numbers, and v0.1 ships it. The
review's three reviewers asked for this before `init` ships. It depends on the figures of Story 3
and the comparison of Story 1, but can be demonstrated on its own.

**Independent Test**: Drive an `init` session to the review's case on `s32k144`; the panel marks
the board as not fitting and shows usable RAM and largest block with their labels; the board
answer lines show the new figures distinct from the chip totals.

**Acceptance Scenarios**:

1. **Given** the review's case and board `s32k144` in `init`, **When** the panel is shown,
   **Then** it marks the model as not fitting and shows the floor against the largest contiguous
   region and the usable RAM, each labelled `source`, the floor labelled `estimated`.
2. **Given** any board answer in `init`, **When** the board lines are shown, **Then** they show
   usable RAM, largest contiguous RAM and application flash, and the chip totals only as chip
   totals.
3. **Given** the same model and board, **When** `init` and `build` each decide whether it fits,
   **Then** they reach the same verdict.

---

### User Story 3 — Every board states what firmware gets, with a checkable source (Priority: P3)

A maintainer or reviewer opens a board description or `docs/ref/boards.md` and finds, besides the
chip totals, the usable RAM, the largest contiguous RAM region and the application flash, the
firmware configuration they are stated against, and one source per figure that a reader can check.
`caravan boards` lists them. A board description that lacks one of these figures or its source is
rejected with rule S-1.

**Why this priority**: It is the data the first two stories read, and it makes the reference page
stop contradicting the files. On its own it already removes the false "RAM available to firmware"
wording.

**Independent Test**: Load the three registered boards; each carries the three figures and a source
for each; removing a figure or its source from a copy of a board file is rejected with rule S-1;
`caravan boards` prints the figures; the reference page's table matches the files.

**Acceptance Scenarios**:

1. **Given** the three registered board descriptions, **When** they are loaded, **Then** each
   states usable RAM, largest contiguous RAM, application flash, the firmware configuration, and a
   non-empty source for each figure.
2. **Given** a board description with a usable-RAM figure but no source for it, **When** it is
   loaded, **Then** it is rejected with rule S-1 naming the missing source.
3. **Given** a board description whose largest contiguous region exceeds its usable RAM, or whose
   usable RAM exceeds the chip total, **When** it is loaded, **Then** it is rejected with a rule
   error naming both figures.
4. **Given** `caravan boards`, **When** it runs, **Then** each line shows the usable figures and
   the chip totals so that a reader cannot mistake one for the other.

---

### Edge Cases

- A floor exactly equal to the gating figure passes; only a floor above it is refused (unchanged
  from today's comparison).
- A floor below the usable RAM but above the largest contiguous region: the outcome depends on
  FR-006 [Q3]. On the s32k144 this is precisely the review's case if usable RAM is about 60 KB and
  the largest region about 28–32 KB.
- A board whose RAM is one region (no split): the largest contiguous region equals the usable RAM,
  and the source says so.
- A board description written by a user before this feature (see the how-to *Add a board*): it
  lacks the new fields and is rejected with rule S-1 naming them; the how-to shows the new fields.
- A figure that cannot be sourced to a checkable reference: it is not entered; the board stays
  unshippable until it is, rather than carrying an unsourced number (Principle VII).
- A run report written before this feature: its fit-check record has the old shape; readers of the
  report are not required to read both shapes (before 1.0, with a note).

## Requirements *(mandatory)*

### Functional Requirements

**Board description**

- **FR-001**: A board description MUST state, besides the chip totals of RAM and flash it keeps,
  three figures in KB, each greater than 0: the **usable RAM** (the RAM a firmware built in the named
  configuration can give the application, the arena included), the **largest contiguous RAM
  region** (the largest single region the arena can be placed in), and the **application flash**
  (the flash an application image can occupy).
- **FR-002**: A board description MUST name the firmware configuration the three figures are
  stated against. [NEEDS CLARIFICATION: Q2 — is "usable" stated against Caravan's own firmware
  skeleton (static arena in `.bss`) or against the vendor's default project, and is a linker script
  an acceptable source for a figure?]
- **FR-003**: Rule S-1 MUST cover each of the three figures: each needs its own non-empty source a
  reader can check. A missing figure or source is rejected naming it.
- **FR-004**: A board description MUST be rejected when its figures contradict each other: largest
  contiguous RAM above usable RAM, usable RAM above the chip's RAM total, or application flash
  above the chip's flash total.
- **FR-005**: The three registered boards (esp32, stm32h743, s32k144) MUST carry all three figures
  with checkable sources. Settling the figures themselves (the S32K144 SRAM split, the ESP32 static
  DRAM limit for the pinned ESP-IDF, the STM32H743 placement of `.bss`) is work of this feature,
  recorded with each source.

**Fit check**

- **FR-006**: The fit check before training MUST compare the working-memory floor with the board's
  RAM figure that bounds what the arena can get, and the weight floor with the application flash,
  instead of the chip totals. [NEEDS CLARIFICATION: Q3 — does the gate refuse on the largest
  contiguous region (which then must bound what any reasonable firmware gives the arena, so a
  refusal is true — Principle V), or does it refuse on usable RAM only and show the largest region
  beside it? On the s32k144 the review's case is refused only in the first variant unless usable
  RAM is below 54 KB.]
- **FR-007**: Every verdict MUST record which board figure it was compared with, that figure's
  value and its source, with the floor labelled `estimated` and the board figure labelled `source`.
  A refusal (rule F-1) MUST name the same.
- **FR-008**: An estimate MUST NOT decide a gate. The fit check computes no arena estimate and no upper
  figure. [NEEDS CLARIFICATION: Q1 (owner) — move the arena estimate to v0.2 `analyze`
  (recommended by the assessment; the session "Release" appends the roadmap line), or keep it in
  v0.1 as Option B, where an `estimated` upper figure is shown and never gates?]
- **FR-009**: `init` and `build` MUST reach the same verdict for the same model and board, because
  they read the same figures through the same comparison.

**Display**

- **FR-010**: `init`'s memory panel MUST show each floor against the board figures of FR-006, with
  provenance labels, and MUST mark a board whose gating figure a floor exceeds as not fitting. Its
  label MUST say that a floor is a lower bound and that the arena the board needs is established
  by emulation or a board run.
- **FR-011**: `init`'s board answer lines MUST show usable RAM, largest contiguous RAM and
  application flash, and any chip total only as a chip total.
- **FR-012**: `caravan boards` MUST list the three figures per board beside the chip totals, worded
  so that they cannot be mistaken for each other.
- **FR-013**: A figure shown by `init`, `build` or `caravan boards` MUST NOT lack a provenance label.

**Report and documents**

- **FR-014**: The fit-check record in the run report changes shape (the board figure compared, its
  name and source). The change MUST be stated in the release notes as a run-report change before
  1.0. The manifest schema and its version do not change (Principle IX).
- **FR-015**: `docs/ref/boards.md` MUST define each of the three figures and the firmware
  configuration, describe the chip totals as chip totals, and list the figures per board; its table
  and the board files MUST agree. The how-to *Add a board* MUST show the new fields.
- **FR-016**: `docs/ref/compatibility.md` MUST state what the fit check compares where it speaks of
  the floor.

**Coordination**

- **FR-017**: The board rules of this feature (the three figures, rule S-1 coverage, FR-004) MUST
  apply to every board description, so that a project board of Spec 017 (`own-board`) is checked by
  the same rules. This feature does not add a manifest field and does not change the manifest
  version; both belong to Spec 017.

### Key Entities

- **Board description**: one target board as data. Keeps the chip totals of RAM and flash; gains
  usable RAM, largest contiguous RAM region, application flash, the firmware configuration they are
  stated against, and a source per figure.
- **Firmware configuration**: the named build setup (skeleton or vendor default, linker layout) a
  usable figure is true for. A figure is only as true as the configuration it names.
- **Floor**: an existing lower bound of the model's flash or working memory, `estimated`, computed
  as today.
- **Fit verdict**: per board and resource, the floor, the board figure compared (its name, value,
  source) and the outcome `below`, `exceeds` or `unknown`.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001** (M1): 3 of 3 registered boards state usable RAM, largest contiguous RAM and application
  flash, each with a source a reader can check (baseline: 0 of 3).
- **SC-002** (M2): The review's case — MobileNetV1-0.25 at 96×96×3, RAM floor 55,296 B
  (`estimated`) — is refused by `build` on the s32k144 and shown as not fitting by `init` (baseline:
  passes both).
- **SC-003** (M3): 100 % of memory figures shown by `init`, `build` and `caravan boards` carry a
  provenance label, and no `estimated` figure other than a floor takes part in a gate decision.
- **SC-004** (M4): `docs/ref/boards.md` and the board files agree on the meaning and the value of
  every memory figure, checked automatically (baseline: they contradict — "available to firmware"
  against a chip total).
- **SC-005**: For 100 % of models and boards tried, `init`'s fit verdict equals `build`'s.

## Assumptions

- **Scope v0.1 (Q6)**: only the three registered boards are covered; `lora32` has firmware under
  `examples/` but no board file and stays out.
- **Required fields (Q5)**: the three figures and their sources are required, not optional,
  consistent with rule S-1 requiring a source for every value today and with Principle VII. This
  decision is reported to the session "Features" for Spec 017; it is confirmed in
  `/speckit-clarify`.
- The chip totals `ram_kb` and `flash_kb` stay in the board description with their current meaning
  as chip totals; only their documented meaning is corrected.
- KB means 1,024 bytes, as in today's comparison.
- The floors and their method do not change; only the board figure they are compared with does.
- Changing the board description format needs no manifest version (Principle IX): board files are
  Caravan's data, not the manifest. The fit-check record in the run report changes shape with a
  note.
- No board is run and no figure is `measured` or `emulated` in this feature; sources are data
  sheets, reference manuals, SDK documentation and, if Q2 allows, linker scripts.

## Out of Scope

- An arena estimate or any upper figure (pending Q1).
- `measured` and `emulated` figures; board runs.
- Per-layer memory, MACs, latency (v0.2 `analyze`).
- Where a board file of one's own lives and how it is loaded (Spec 017 `own-board`).
- Changes to the firmware skeletons.
- New verbs.
