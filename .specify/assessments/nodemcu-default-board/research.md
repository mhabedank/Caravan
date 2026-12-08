# Idea Research: NodeMCU v2 "Amica" (ESP8266) as the default board

- **Slug**: nodemcu-default-board
- **Created**: 2026-12-08
- **Evidence confidence (overall)**: medium

The owner's answers of 2026-12-08 (recorded in `intake.md`) fix the board and the meaning of
"default". This note checks whether the board can carry Caravan's runtime and what in the
repository the change reaches.

## Users & Demand

- The owner has the board on the bench and wants it as the board the project documents and runs
  first. — [source: owner, 2026-12-08, answers in this session] (confidence: high, cited)
- Principle VII: "Boards already on the bench come first; a new board is justified in the spec
  that adds it." The bench is the stated reason here, which the constitution accepts. —
  [source: `.specify/memory/constitution.md`, Development Workflow / targets] (confidence: high, cited)
- Principle X wants a named model. The zoo measured `pace-cnn` on an ESP8266, and feature 007
  recorded that Caravan has no board description for it. — [source:
  `specs/007-release-0-1-0/tasks.md:385`] (confidence: high, cited)
- No reader or user other than the owner has asked for the ESP8266. — ASSUMPTION (nothing found in
  the repository; confidence: medium)

## Prior Art

- **Spec 017 (`own-board`, PR #36, branch `claude/017-own-board`).** Uses the same board, the
  "NodeMCU (ESP8266), ESP-12E", as its acceptance example. It says explicitly that this board file
  "stays a project file in tests and in the how-to and does not become a shipped board", and it
  puts "new shipped boards" out of scope. This idea reverses that one sentence. — [source:
  `specs/017-own-board/spec.md` on that branch, Assumptions "Driver" and "Out of scope"]
  (confidence: high, cited)
- **Spec 018 (`board-memory-figures`, PR #37).** Q6 limits v0.1 to "only the three registered
  boards" (esp32, stm32h743, s32k144). FR-002/FR-005 make three memory figures (usable RAM,
  largest contiguous RAM, application flash) *required* on every board description, with sources.
  A fourth shipped board must carry them, and on the ESP8266 these figures are exactly where it is
  tight. — [source: `specs/018-board-memory-figures/spec.md` on that branch, lines 138–151, 235]
  (confidence: high, cited)
- **Spec 009 (docs and board guide).** T047 (the owner follows the LoRa32 guide on their board) and
  T048 (commit the run record) are open. `examples/lora32/` is on `main` and built by
  `.github/workflows/firmware.yml`. — [source: `specs/009-docs-and-board-guide/tasks.md:470–475`,
  `.github/workflows/firmware.yml:5–8`] (confidence: high, cited)
- **Tutorial part 3 today.** Firmware `examples/esp32/` for `esp32dev`, ESP-IDF 5.5.3 through
  PlatformIO `espressif32 6.13.0`, runtime `esp-tflite-micro 1.4.1`, arena `kArenaBytes = 48 * 1024`.
  The build is recorded at 62,856 bytes of RAM and 334,717 bytes of flash (`estimated`, linker,
  2026-10-27). The firmware workflow builds it on every release; a broken build blocks the release.
  — [source: `examples/esp32/platformio.ini`, `examples/esp32/src/main.cc:45`,
  `docs/ref/compatibility.md`, `.github/workflows/firmware.yml`] (confidence: high, cited)
- **No board run is recorded yet.** The board-runs index names "a generic ESP32" as the first. —
  [source: `docs/ref/board-runs/index.md`] (confidence: high, cited)
- **Code has no default board.** `src/caravan` names no default target. `init` asks for boards as a
  multi-select over the registry (`src/caravan/init/line.py:235`). "`init` proposes the NodeMCU"
  is new behaviour, not a changed constant. — [source: grep of `src/caravan`] (confidence: high, cited)
- **The board schema already allows a board without accelerated kernels** (`accel` "none",
  `src/caravan/targets/kernels.py:28`). `emulator: null` with a source is allowed (esp32 does it).
  So an ESP8266 description needs no schema change of its own. — [source: code] (confidence: high, cited)

## Market & Context

- The NodeMCU v2 "Amica" (ESP-12E, ESP8266EX, 4 MB flash, CP2102 USB bridge, narrow enough to leave
  a free row on each side of a breadboard) is among the cheapest and most common hobby boards.
  The wide v3 "LoLin" carries the same module. — ASSUMPTION (general knowledge; no source fetched;
  confidence: medium)
- PlatformIO's board id for it is `nodemcuv2` on the `espressif8266` platform, with the Arduino
  framework or the ESP8266 RTOS SDK. — ASSUMPTION (general knowledge; confidence: medium)
- Cost of doing nothing: the project documents a board the owner does not run first, and the
  first `measured` record waits for an ESP32 or LoRa32 run. — [source: owner answer, board-runs
  index] (confidence: medium, cited)

## Data & Constraints

- **The runtime component does not cover the chip.** `esp-tflite-micro` is an ESP-IDF component;
  its registry pages list ESP-IDF `release/v4.4` and later (newer listings v5.1 to v6.0) and name
  ESP32, ESP32-S3, ESP32-C3 and ESP32-P4 in their benchmarks. The ESP8266 is not built with
  mainline ESP-IDF but with the separate ESP8266 RTOS SDK or the Arduino core. — [source: web search
  snippets of components.espressif.com (not fetched, host not allowlisted); ESP8266 SDK split is
  ASSUMPTION] (confidence: medium)
- **ESP-NN does not cover the chip.** ESP-NN selects assembly kernels on ESP32-S3/P4 and "generic
  optimisations" on ESP32 and ESP32-C3; it is an ESP-IDF component too. No ESP8266 path is named.
  So the board's `accel` is `none`: every operator runs on TFLM's reference kernels. — [source:
  web search snippets of the esp-nn registry readme 1.4.x/1.6.0 (not fetched)] (confidence: medium)
- **TFLM itself is portable.** It needs no heap and no OS and is described as running in as little
  as 16 KB of RAM; the model is read from flash and only the arena is RAM. Its README lists Xtensa
  among build targets, but not the ESP8266 by name. So the runtime is possible in principle, but no
  vendor-maintained, pinned package for this chip was found. — [source: TFLM paper, arXiv 2010.08678;
  TFLM README mirrors] (confidence: medium, cited)
- **RAM is the hard limit.** The ESP8266EX has about 80 KB of data RAM; with Wi-Fi running in
  station mode, roughly 50 KB is left for heap and data. — ASSUMPTION (figures as recalled from the
  Espressif data sheet; not fetched; must be checked and cited in the board description,
  rule S-1; confidence: medium)
- **The tutorial firmware does not fit as it is.** It reserves a 48 KB arena and links to
  62,856 bytes of RAM on the ESP32 (`estimated`). On the ESP8266 the arena, the runtime's own state
  and the test windows must all fit in about 50–80 KB. Whether the tutorial model's arena fits is
  not known: no `measured` arena exists for it on any board. — [source: `examples/esp32/src/main.cc:45`,
  compatibility page; the ESP8266 figure is the assumption above] (confidence: medium)
- **CPU:** Xtensa L106 at 80 MHz (160 MHz optional), no FPU. The firmware's float steps (DEQUANTIZE,
  float inputs) run in software. Latency is not part of a board run (board-runs index), so this
  costs time, not correctness. — ASSUMPTION (general knowledge; confidence: medium)
- **Principle II:** Caravan must not become an inference runtime. Consuming a pinned TFLM build is
  fine. Carrying its own ESP8266 port of TFLM (a vendored, patched source tree) would come close. —
  [source: constitution, Principle II] (confidence: high, cited)
- **Principle IV:** the first board run on the Amica produces `measured` figures only for that
  board, revision and clock. — [source: constitution, Principle IV; `docs/ref/board-runs/index.md`]

## Evidence Against the Idea

- **No maintained runtime package for the chip was found.** Everything the ESP32 path relies on
  (ESP-IDF, `esp-tflite-micro`, ESP-NN) stops at the ESP32 family. The firmware path for the
  ESP8266 has to be found first, and if it means maintaining a TFLM port, that conflicts with
  Principle II.
- **The default board would be the smallest board on the list.** At about 50–80 KB of RAM it sits
  between the s32k144 (64 KB) and the esp32 (520 KB), so the tutorial's model and arena may have to
  shrink. The tutorial would then teach on the tightest board instead of a roomy one.
- **It reverses decisions made today.** Spec 017 keeps the NodeMCU as a project file. Spec 018
  limits v0.1 to three boards. Spec 009's board run T047/T048 targets the LoRa32. The firmware
  workflow, the tutorial, the README and the compatibility page all name the ESP32.
- **No accelerated kernels.** The model zoo comparison on the ESP8266 (`pace-cnn`) will run on
  reference kernels only.

## Gaps & Open Questions

- Which firmware route the Amica takes (Arduino core with a TFLM library, the ESP8266 RTOS SDK
  with TFLM sources, or something else), and whether a maintained, pinnable package exists. To be
  settled by a spike on the owner's board, not by reading.
- Whether the tutorial model and its test windows fit the ESP8266's RAM. To be settled by the same
  spike (`arena: used …`, `measured`).
- The data sheet figures for RAM and flash, with sources (S-1).
- Whether `esp32.yaml` stays a shipped board. ASSUMPTION: it stays. The owner asked to replace the
  tutorial and the guide, not to drop the board.

## Sources

- Repository files cited inline (no fetch).
- `https://components.espressif.com/components/espressif/esp-tflite-micro` (host:
  components.espressif.com, policy: search result snippet only, not fetched)
- `https://components.espressif.com/components/espressif/esp-nn` (host: components.espressif.com,
  policy: search result snippet only, not fetched)
- `https://arxiv.org/pdf/2010.08678v2` (host: arxiv.org, policy: search result snippet only, not
  fetched)
- `https://github.com/espressif/esp-tflite-micro` (host: github.com, policy: allowlisted; search
  result only, not fetched)
