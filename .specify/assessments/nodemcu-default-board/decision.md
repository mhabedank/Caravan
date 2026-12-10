# Decision: NodeMCU v2 "Amica" (ESP8266) as the default board

- **Slug**: nodemcu-default-board
- **Decided**: 2026-12-08
- **Verdict**: go
- **Artifacts reviewed**: intake.md, research.md, problem.md, concept.md

## Scorecard

| Criterion | Rating | Justification |
|-----------|--------|---------------|
| Problem validity | strong | The owner's own board has no description, firmware or run, while the site documents boards that are not run first. The owner answered what "default" means (all four senses) and which board (v2 Amica). |
| Evidence strength | adequate | Repository facts are cited (high). The runtime and RAM limits rest on search snippets and recalled data-sheet figures (medium). Enough to shape and gate; the gate itself produces `measured` evidence. |
| Value vs. inaction | adequate | Inaction leaves the first `measured` record waiting for a board that is not on the bench. Nothing breaks, so the value is a project whose story runs on the owner's hardware. |
| Feasibility / appetite | adequate | Medium to large. Two real unknowns: no vendor TFLM package for the ESP8266 was found (ESP-IDF components stop at the ESP32 family), and RAM is about 50–80 KB against a tutorial firmware at 62,856 bytes on the ESP32. Option B puts both behind a gate. |
| Strategic fit | strong | Principle VII: boards on the bench come first. Principle X: `pace-cnn` was measured on an ESP8266 in the zoo. The board schema already allows `accel: none`. |
| Risk posture | adequate | Risks are named and bounded: a Caravan-owned TFLM port would touch Principle II and stops the feature; Specs 017 and 018 must be reordered by Features; Spec 009's T047/T048 change target. |

## Verdict & Rationale

**Go, with Option B.** The owner's intent is clear and answered in full. The constitution allows the
change without amendment as long as the firmware consumes a pinned TFLM build and does not carry
its own port. Feasibility is not proven, so the spec opens with a gate: a run of the tutorial
model on the owner's Amica, recorded as `measured`, before any doc is rewritten. If the gate fails,
the feature stops with a record and goes to the owner.

No constitution amendment is needed now. One becomes possible only if the gate shows that the only
route is a TFLM port Caravan would maintain (Principle II); that question then goes to the owner
first.

## If go — Handoff to `/speckit-specify`

- **Problem**: The board Caravan documents and runs first (generic ESP32 for the tutorial, LoRa32
  for the guide) is not the owner's board. The owner's ESP8266 NodeMCU v2 "Amica" has no
  description, no firmware and no run, so nothing the project shows can be repeated on it.
- **Chosen approach**: Option B, board run first, then switch.
  1. Gate (P1): a pinned, maintained TFLM build for the ESP8266 (no Caravan-owned port), the
     tutorial model's firmware for the Amica, a run on the owner's board through Remote Control,
     and the record under `docs/ref/board-runs/` with agreement and arena labeled `measured`.
     Stop and report to the owner if no such build exists or the model cannot fit.
  2. Board (P2): a shipped board description for the Amica, every value sourced (S-1),
     `accel: none`, `emulator: null` with its reason, and Spec 018's three memory figures.
  3. Default (P3): tutorial part 3 on the Amica; `caravan init` proposes it; the firmware workflow
     builds its firmware and blocks the release on failure; the ESP32 tutorial path and the LoRa32
     guide leave the site; compatibility page, board-runs index and README follow.
- **In scope**: the gate and its run record; the shipped board description; the Amica firmware
  under `examples/`; tutorial part 3; `init`'s proposal; the firmware workflow; the site pages that
  name the board.
- **Out of scope**: accelerated kernels for the ESP8266; a TFLM port maintained by Caravan;
  removing `esp32.yaml` from the shipped boards (assumed to stay); latency, Wi-Fi, OTA; the project
  board field (Spec 017) and the memory figure fields (Spec 018), which this feature uses but does
  not define.
- **Success metrics**: 1 board run on the Amica recorded, agreement and arena `measured` (baseline
  0 on any board); the Amica firmware builds in the firmware workflow; `caravan boards` lists 4
  shipped boards with sources (baseline 3); `caravan init` proposes the Amica; no page names the
  ESP32 or LoRa32 as the board to buy.
- **Carried-forward open questions**:
  - The firmware route: Arduino core with a TFLM library, or the ESP8266 RTOS SDK with TFLM, and
    which one can be pinned.
  - Whether the tutorial model fits about 50–80 KB of RAM, or the tutorial needs a smaller model.
  - The board identifier (Technical Baseline: no vendor product names in identifiers that outlive
    a release, so perhaps `esp8266` rather than `nodemcu`).
  - Ordering with Spec 017 (PR #36), which says the NodeMCU "does not become a shipped board" and
    puts new shipped boards out of scope, and Spec 018 (PR #37), whose Q6 limits v0.1 to the three
    registered boards. Features orders the three.
  - What becomes of Spec 009's open T047/T048 (LoRa32 board run) and of `examples/esp32` and
    `examples/lora32`: kept off the site, or removed. Release records this on the roadmap.
  - Whether `esp32.yaml` stays shipped (assumed yes; confirm with the owner).
