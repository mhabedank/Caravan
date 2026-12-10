# Problem Definition: NodeMCU v2 "Amica" (ESP8266) as the default board

- **Slug**: nodemcu-default-board
- **Created**: 2026-12-08
- **Inputs used**: intake.md, research.md, the owner's answers of 2026-12-08

## Problem Statement

The board Caravan documents and runs first, a generic ESP32 for the tutorial and a LoRa32 for the
board guide, is not the board the owner has on the bench. The owner's board, the ESP8266 NodeMCU v2
"Amica", has no board description, no firmware and no recorded run. So nothing the project shows
end to end can be repeated on it.

## Affected Users & Stakeholders

- **Users**: the owner. They want to follow the tutorial and produce the first `measured` record
  on the board they have.
- **Users**: readers of the tutorial. They would buy the board the tutorial names. The Amica is
  cheap and common, but it has the least RAM of the documented options.
- **Stakeholders**: Features. Specs 017 and 018 (open PRs) take positions this idea changes and
  must be ordered against it.
- **Stakeholders**: Release. The roadmap and Spec 009's open board run (T047/T048) change.

## Goals

- The Amica is a shipped board (`caravan boards` lists it), with a source for every value (S-1)
  and the memory figures Spec 018 requires.
- Tutorial part 3 builds, flashes and runs on the Amica, and the firmware workflow builds that
  firmware on every release.
- `caravan init` proposes the Amica as the target.
- The first record under `docs/ref/board-runs/` is a run on the Amica, its numbers labeled.
- The ESP32 tutorial path and the LoRa32 guide leave the site.

## Non-Goals

- Accelerated kernels for the ESP8266. There are none; reference kernels are what it runs.
- Removing `esp32.yaml` as a shipped board (ASSUMPTION; see open questions).
- Writing or maintaining an inference runtime or a TFLM port of Caravan's own (Principle II).
- Latency figures. A board run records agreement and the arena, not timing.
- Wi-Fi, OTA or any use of the board beyond running the test windows over the serial port.

## Success Metrics

- 1 of 1 board run on the Amica recorded, with the agreement of the test windows and
  `arena: used …` labeled `measured` (baseline: 0 board runs on any board).
- The tutorial firmware for the Amica builds in the firmware workflow (baseline: it builds for
  `esp32dev` and `lora32`).
- `caravan boards` lists 4 shipped boards including the Amica, each value with a source
  (baseline: 3).
- `caravan init` with no board given proposes the Amica (baseline: no proposal).
- The site names no ESP32 or LoRa32 as the board to buy (baseline: the tutorial names `esp32dev`).

## Cost of Inaction

The tutorial keeps pointing at a board the owner does not run first, and the first `measured`
record waits for a board that is not on the bench. Spec 017 still describes the Amica, but only as
a test fixture.

## Open Questions

- Whether a maintained, pinnable TFLM build for the ESP8266 exists (research: none found). If the
  only route is a port Caravan would carry, this goes to the owner (Principle II).
- Whether the tutorial model fits about 50–80 KB of RAM with its arena and test windows, or the
  tutorial's model has to shrink.
- Whether `esp32.yaml` stays shipped (assumed yes) and whether `examples/esp32` stays in the
  repository off the site, as `examples/lora32` is today.
