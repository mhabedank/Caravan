# Feature Specification: The ESP8266 NodeMCU v2 "Amica" as the Default Board

**Feature Branch**: `claude/spec-021-nodemcu-default-board`

**Created**: 2026-12-08

**Status**: Draft

**Input**: Handoff from "Assess: nodemcu-default-board", verdict **go**, Option B
(`.specify/assessments/nodemcu-default-board/decision.md`, branch
`claude/assess-nodemcu-default-board`, draft PR #44). The owner wrote on 2026-12-08:

> große änderung: das standard board wird das nodemcu sein, nicht das große sondern das kleine

and answered: the board is the ESP8266 NodeMCU v2 "Amica" (the narrow one). "Default" means all
four: tutorial part 3, a shipped board, the board `init` proposes, and the first board run. The
ESP32 tutorial path and the LoRa32 guide are replaced. Reason: the board is on the owner's bench.

*In short: run the tutorial model on the owner's Amica first; only if that works, ship the board and
make it the default everywhere the project names one.*

## Context

Caravan documents a board the owner does not run first. Tutorial part 3 builds `examples/esp32/`
for a generic ESP32 (`esp32dev`), the board guide of feature 009 is written for the LoRa32, and
the board-runs index names "a generic ESP32" as the first record. No board run is recorded on any
board yet. The owner's board, an ESP8266 NodeMCU v2 "Amica" (ESP-12E module), has no board
description, no firmware and no run.

The assessment found two real unknowns, and Option B puts both in front of every doc change:

1. **Runtime.** Everything the ESP32 path relies on (ESP-IDF, `esp-tflite-micro`, ESP-NN) stops at
   the ESP32 family. A pinned, maintained build of TensorFlow Lite Micro for the ESP8266 has to be
   found; Caravan carrying its own port would conflict with Principle II.
2. **Memory.** The ESP8266 has roughly 50–80 KB of data RAM (assumption, to be sourced). The
   tutorial firmware links to 62,856 bytes of RAM on the ESP32 with a 48 KB arena (`estimated`).
   Whether the tutorial model fits is unknown.

Constitution: no amendment is needed. Principle VII ("boards already on the bench come first") is
the stated justification for the new board. The board schema already allows `accel: none` and
`emulator: null` with a source.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The tutorial model runs on the owner's Amica (Priority: P1) — the gate

The owner connects the Amica, builds the firmware for the tutorial model (`picket-mlp`, as exported
by tutorial part 1), flashes it, and the board answers the test windows. Its answers are compared
with the int8 model's answers on the host, and the result is recorded under
`docs/ref/board-runs/` with the agreement and the arena labeled `measured`.

**Why this priority**: Nothing else in this feature may proceed on an assumption. If no pinned,
maintained runtime build exists for the chip, or the model does not fit, the feature stops here and
the owner decides; no page is rewritten for a board on which nothing has run.

**Independent Test**: Build and flash the Amica firmware on the owner's board through Remote
Control, capture the serial output, and check that a run record exists with every number labeled.
Delivers the project's first `measured` evidence on any board.

**Acceptance Scenarios**:

1. **Given** the tutorial model exported by tutorial part 1 and the Amica connected to the owner's
   computer, **When** the firmware is built and flashed, **Then** the board reports, for every test
   window, its answer next to the host's, and a final count of agreeing windows and the arena the
   runtime used.
2. **Given** that run, **When** the record is written, **Then** it holds the date, board and
   revision, CPU clock, firmware, Caravan version, toolchain and runtime build with their pinned
   versions, model, agreeing windows, largest difference in quantization steps and arena, and every
   number carries `measured`, `emulated` or `estimated`.
3. **Given** a search for a runtime build, **When** none exists that is pinned and maintained
   outside Caravan, **Then** the feature stops, the finding is recorded, and the owner is asked
   before anything else is done.
4. **Given** a runtime build, **When** the tutorial model, its arena and its test windows do not
   fit in the board's RAM, **Then** the feature stops with the measured or linker figures recorded,
   and the owner is asked; this feature does not choose a smaller model.

---

### User Story 2 - The Amica is a shipped board (Priority: P2)

A user lists the boards Caravan knows and finds the Amica beside the three existing ones, with a
source for every value, the three memory figures that feature 018 defines, no accelerated kernels,
and a stated reason why no emulator is available. A manifest that names it validates, and
`caravan check` measures the model against its budget.

**Why this priority**: The default board must be a board Caravan knows. It comes after the gate so
that the description records a board on which the runtime has actually run.

**Independent Test**: `caravan boards` lists four boards; the new description passes the board
rules (S-1 sources, E-1 emulator) and a manifest naming it passes `caravan check`.

**Acceptance Scenarios**:

1. **Given** the shipped boards, **When** a user runs `caravan boards`, **Then** four boards are
   listed, the Amica among them, each value with its source.
2. **Given** the Amica description, **When** it is read, **Then** it declares no accelerated
   kernels with the reason (the vendor's kernel library covers only the ESP32 family) and no
   emulator with the reason (no supported platform for the chip in the emulator's board list).
3. **Given** the Amica description, **When** it is read, **Then** it carries the three memory
   figures of feature 018, each sourced, and the RAM figure is the one available to the
   application, not the chip's total.
4. **Given** a manifest that targets the Amica, **When** the model exceeds the board's figures,
   **Then** `caravan check` fails as it does for every other board (Principle V).

---

### User Story 3 - The Amica is the default (Priority: P3)

A new reader follows tutorial part 3 and builds, flashes and checks the firmware on an Amica.
`caravan init` proposes the Amica as the board. The release cannot ship if the Amica firmware does
not build. No page tells a reader to buy an ESP32 or a LoRa32 any more.

**Why this priority**: This is what the owner asked for, but it is only worth doing once P1 and P2
hold.

**Independent Test**: Follow tutorial part 3 as written on an Amica; run `caravan init` on the
synthetic data and read the proposed board; break the Amica firmware build on a branch and see the
firmware workflow fail; search the published site for the ESP32 or LoRa32 as a board to buy.

**Acceptance Scenarios**:

1. **Given** tutorial part 3, **When** a reader follows it on an Amica, **Then** every step runs as
   written and ends with the board's answers compared with the host's.
2. **Given** `caravan init` on data where the board is not given, **When** it builds its proposal,
   **Then** the proposed board is the Amica, and the user can still choose any other board.
3. **Given** the firmware workflow, **When** the Amica firmware does not build, **Then** the
   workflow fails and the release is blocked.
4. **Given** the published site, **When** a reader looks for the board to use, **Then** the Amica
   is named; the ESP32 tutorial path and the LoRa32 guide are gone, and the compatibility page, the
   board-runs index and the README name the Amica and its run.

---

### Edge Cases

- **Only a Caravan-maintained port would work.** The feature stops; the question goes to the owner
  first, because it touches Principle II and possibly a constitution amendment.
- **The model fits only without Wi-Fi.** The firmware does not use Wi-Fi (out of scope), so the
  usable RAM in the description is the figure without it, and the description says so.
- **The arena fits but the test windows do not.** The firmware must still check every window the
  export provides; if it cannot hold them in RAM, they are read from flash. If neither works, the
  gate fails as in Story 1, scenario 4.
- **Agreement is not total.** The record states the count and the largest difference as reported;
  a session does not judge whether the result is good enough (Principle XI). The owner decides
  whether the gate passed.
- **The wide v3 "LoLin" or another ESP-12E board.** Same module; the description and the tutorial
  name the v2 Amica as the board run on, and say only what was run.
- **The board is not reachable.** The owner's computer is offline or Remote Control is not
  connected: the gate waits; nothing in P2 or P3 starts on an assumed result.
- **Feature 018 is not merged.** P2 waits for it or is rebased onto it; this feature does not
  define the memory fields.

## Requirements *(mandatory)*

### Functional Requirements

**Gate (P1)**

- **FR-001**: The Amica firmware MUST consume a pinned build of TensorFlow Lite Micro that is
  maintained outside Caravan. Caravan MUST NOT carry, patch or maintain its own port of the
  runtime (Principle II).
- **FR-002**: The firmware route MUST be [NEEDS CLARIFICATION: Arduino core for the ESP8266 with a
  TFLM library, or the ESP8266 RTOS SDK with TFLM — which one, given that the pin must hold and
  stay maintained?].
- **FR-003**: Every version in the firmware's build — platform, framework, runtime build — MUST be
  pinned and recorded (Principle III).
- **FR-004**: The firmware MUST run the tutorial model on every test window the export provides and
  report, per window, the board's answer and the host's, then the count of agreeing windows, the
  largest difference in quantization steps and the arena the runtime used.
- **FR-005**: The board run MUST be made on the owner's Amica through Remote Control; the session
  builds, flashes and records what the board reports, and does not choose models or thresholds
  (Principle XI).
- **FR-006**: The run record MUST be written under `docs/ref/board-runs/` with the fields the
  board-runs index lists, every number labeled `measured`, `emulated` or `estimated`
  (Principle IV). The toolchain field MUST describe the ESP8266 toolchain, not ESP-IDF.
- **FR-007**: If no runtime build satisfying FR-001 exists, or the model does not fit, the feature
  MUST stop with a record of the finding, and the owner MUST be asked before any P2 or P3 work.

**Board (P2)**

- **FR-008**: Caravan MUST ship a board description for the Amica, identified as
  [NEEDS CLARIFICATION: board identifier — `esp8266` (chip, as `esp32` is) or another name? The
  Technical Baseline forbids vendor product names such as `nodemcu` in identifiers that outlive a
  release].
- **FR-009**: Every value in the description MUST carry a source (rule S-1): clock, RAM, flash,
  core, interfaces, toolchain and runtime.
- **FR-010**: The description MUST declare no accelerated kernels (`accel: none`) with the reason,
  and no emulator (`emulator: null`) with the reason (rule E-1).
- **FR-011**: The description MUST carry the three memory figures defined by feature 018 (usable
  RAM, largest contiguous RAM, application flash), each with its source.
- **FR-012**: `esp32.yaml` MUST remain a shipped board.

**Default (P3)**

- **FR-013**: Tutorial part 3 MUST build, flash and check the firmware on the Amica; the firmware
  project for it MUST live under `examples/`.
- **FR-014**: `caravan init` MUST propose the Amica as the board when the user has not given one;
  every shipped board MUST stay selectable.
- **FR-015**: The firmware workflow MUST build the Amica firmware on every release and on pull
  requests that change it, and a failed build MUST block the release.
- **FR-016**: The published site MUST NOT name the ESP32 or LoRa32 as the board to use or buy: the
  ESP32 tutorial path and the LoRa32 guide leave the site, and the compatibility page, the
  board-runs index and the README name the Amica.
- **FR-017**: Every page that names the Amica's figures MUST label them as the record does.

### Key Entities

- **Board run record**: one run of one model on one physical board, with its date, board and
  revision, clock, firmware, Caravan version, toolchain and runtime versions, model, agreement,
  largest difference and arena, every number labeled.
- **Board description (Amica)**: the shipped description of the ESP8266 NodeMCU v2 "Amica":
  identifier, family, core, clock, memory figures, interfaces, toolchain, runtime, kernels, emulator,
  each value with its source.
- **Amica firmware**: the firmware project under `examples/` that the tutorial builds and the
  firmware workflow compiles; it consumes the exported model and its test windows unchanged.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 1 board run of the tutorial model on the Amica is recorded, with agreement and arena
  labeled `measured` (baseline: 0 runs on any board).
- **SC-002**: The Amica firmware builds in the firmware workflow; a deliberately broken build fails
  the workflow (baseline: no Amica firmware).
- **SC-003**: `caravan boards` lists 4 shipped boards, every value of the Amica sourced
  (baseline: 3).
- **SC-004**: `caravan init` on the synthetic data proposes the Amica in 1 of 1 runs.
- **SC-005**: 0 published pages name the ESP32 or LoRa32 as the board to use or buy.
- **SC-006**: A reader with an Amica follows tutorial part 3 from start to board answers without a
  step that is not written on the page.

## Assumptions

- The board is the ESP8266 NodeMCU v2 "Amica" (ESP-12E, 4 MB flash, CP2102 USB bridge) on the
  owner's bench; figures not yet sourced (RAM about 80 KB data RAM, about 50 KB with Wi-Fi; clock
  80 MHz, 160 MHz optional; no FPU) are assumptions until the description cites them.
- The tutorial model stays `picket-mlp`. If it does not fit, choosing another model is the owner's
  decision, not this feature's.
- Latency, throughput, energy, Wi-Fi and OTA are out of scope; a board run holds no timing.
- Accelerated kernels for the ESP8266 are out of scope; every operator runs on reference kernels.
- `esp32.yaml` stays shipped (FR-012). `examples/esp32` and `examples/lora32` stay in the
  repository but leave the site (owner, 2026-12-08, relayed by Features; roadmap line in PR #42).
- The Amica as default board belongs to v0.1 (owner, 2026-12-08, relayed by Features).
- Spec 018 (PR #37) defines the memory figure fields; P2 is planned after its merge or rebased onto
  it. Spec 017 (PR #36) is the route for project boards; the Amica becomes a shipped board here.
- Spec 009's T047/T048 (LoRa32 run) are dropped (owner, 2026-12-08, relayed by Features). The Amica
  run of this feature is the project's first board run.
- The board run needs the owner's computer through Remote Control; the session asks when it is
  time.
