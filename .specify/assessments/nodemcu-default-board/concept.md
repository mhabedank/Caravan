# Concept: NodeMCU v2 "Amica" (ESP8266) as the default board

- **Slug**: nodemcu-default-board
- **Created**: 2026-12-08
- **Recommended option**: B — Board run first, then switch

## Options

### Option A — Switch everything at once
- **Sketch**: In one feature, add the shipped board description, write the Amica firmware, rewrite
  tutorial part 3, make `init` propose the board, remove the ESP32 and LoRa32 paths from the site,
  and swap the firmware workflow's targets. The board run follows the merge, as Spec 009 planned
  for the LoRa32.
- **Appetite**: large
- **Trade-offs**: One pull request, and the site is consistent at once. But the docs would promise
  a board on which nothing has run, and the firmware route and the RAM fit are unknown. If either
  fails after the rewrite, the tutorial points at a board it cannot serve.
- **Rabbit holes**: finding a TFLM build for the ESP8266; shrinking the tutorial model to fit;
  rewriting docs twice.

### Option B — Board run first, then switch
- **Sketch**: One feature with a gate inside it.
  1. **Gate (P1):** settle the firmware route for the Amica. It must be a pinned, maintained
     package or build of TFLM, not a port Caravan carries. Build the tutorial model's firmware and
     run it on the owner's board through Remote Control. Record the run under
     `docs/ref/board-runs/` with `measured` agreement and arena. If no route exists without a
     Caravan-owned port, or the model cannot fit, stop and report to the owner.
  2. **Board (P2):** ship a board description for the Amica (its identifier follows the Technical
     Baseline's rule against vendor product names) with S-1 sources, `accel: none`,
     `emulator: null` with its reason, and Spec 018's three memory figures.
  3. **Default (P3):** tutorial part 3 on the Amica; `init` proposes it; firmware workflow builds
     it; the ESP32 tutorial and the LoRa32 guide leave the site; compatibility page and README
     follow.
- **Appetite**: medium to large
- **Trade-offs**: The docs change only after the board has answered, which is what Principle IV
  asks of the compatibility page. The feature can stop cleanly after the gate with a record and
  no half-rewritten site. It costs one board session on the owner's machine before the docs work.
- **Rabbit holes**: the RAM fit (the tutorial model may need a smaller variant); the firmware's
  float input path without FPU; choosing between the Arduino core and the ESP8266 RTOS SDK.

### Option C — Ship the board, keep the ESP32 as the default
- **Sketch**: Add the Amica as a fourth shipped board and a second firmware, leave tutorial and
  guide on the ESP32.
- **Appetite**: medium
- **Trade-offs**: Smallest risk, but it is not what the owner asked: they chose to replace the
  tutorial and the guide.
- **Rabbit holes**: same firmware route question as B.

## Recommendation

**Option B.** It delivers what the owner asked for (all four meanings of "default", ESP32 and
LoRa32 off the site) and puts the two real unknowns, the firmware route and the RAM fit, in front,
where they are answered by the board itself and labeled `measured`. It meets the success metrics in
`problem.md` in order, and a failure at the gate leaves a record instead of a broken tutorial.

## Out of Scope (for the recommended option)

- Accelerated kernels for the ESP8266; any change to ESP-NN or CMSIS-NN data.
- A TFLM port maintained by Caravan (Principle II); if it turns out to be needed, the owner decides.
- Removing `esp32.yaml` from the shipped boards (assumed to stay).
- Latency figures, Wi-Fi, OTA.
- Project boards (Spec 017) and the memory figure fields themselves (Spec 018); this feature only
  uses them.

## Assumptions to Validate

- A maintained TFLM build for the ESP8266 can be pinned (Arduino core library or RTOS SDK route).
- The tutorial model, its arena and its test windows fit in the RAM left on the ESP8266.
- The ESP8266 data sheet gives citable RAM and flash figures for the description (S-1) and for
  Spec 018's three figures.
- `esp32.yaml` stays shipped; `examples/esp32` and `examples/lora32` may stay in the repository off
  the site (as `examples/lora32` is today) or go; the spec decides.
- No constitution amendment is needed: Principle VII lets a board on the bench come first, the
  Technical Baseline's runtime stays TFLM, and the board schema already allows `accel: none`.
