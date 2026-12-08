# Idea Intake: NodeMCU (the small one) as the default board

- **Slug**: nodemcu-default-board
- **Created**: 2026-12-08
- **Source**: pasted text (the owner, relayed by the session "Release", 2026-12-08)
- **Type**: other (change of direction)

## Idea (as captured)

> „große änderung: das standard board wird das nodemcu sein, nicht das große sondern das kleine“

(The owner's words, verbatim; relayed by "Release" to the group session "Assess" on 2026-12-08.)

## Restated

The owner wants Caravan's default board to change to a NodeMCU, specifically the small variant
rather than the large one.

## Origin & Context

- **Raised by**: the owner, 2026-12-08
- **Trigger**: [NEEDS CLARIFICATION: what prompted the change — hardware on hand, cost, audience, tutorial]

## Touches (named by "Release", not yet checked)

- Spec 009 (LoRa32 guide, board run T047/T048)
- Spec 017 (a board of one's own)
- Spec 018 (Q6: only the three registered boards)
- `docs/ref/compatibility.md`
- Technical Baseline: whether TFLM / esp-nn support the board at all

## First-Glance Unknowns

- [NEEDS CLARIFICATION: which NodeMCU exactly — ESP8266 or ESP32 based, and which board ("the small one", e.g. which revision / width)]
- [NEEDS CLARIFICATION: what "default board" means — the tutorial's board, the board `init` proposes, the board guide, the compatibility page's reference, or all of these]
- [NEEDS CLARIFICATION: what happens to the current default and to the LoRa32 guide and its board runs]
- [NEEDS CLARIFICATION: whether TFLM and esp-nn run on the chosen chip within its RAM and flash (Technical Baseline, Principle V)]
- [NEEDS CLARIFICATION: whether it needs a constitution amendment or only a roadmap change]
