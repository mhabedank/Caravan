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
- **Trigger**: the board is on the owner's bench ("liegt auf dem Tisch"), answered 2026-12-08

## Touches (named by "Release", not yet checked)

- Spec 009 (LoRa32 guide, board run T047/T048)
- Spec 017 (a board of one's own)
- Spec 018 (Q6: only the three registered boards)
- `docs/ref/compatibility.md`
- Technical Baseline: whether TFLM / esp-nn support the board at all

## First-Glance Unknowns

- Which NodeMCU: **answered** 2026-12-08 — the ESP8266 NodeMCU v2 "Amica" (the narrow one; the
  wide v3 "LoLin" is "the big one").
- What "default board" means: **answered** 2026-12-08 — all four: the board of tutorial part 3, a
  shipped board description, the board `init` proposes, and the board of the first board run.
- The current default and the LoRa32 guide: **answered** 2026-12-08 — both are replaced; the
  tutorial and the guide show only the NodeMCU.
- Whether TFLM and esp-nn run on the chosen chip within its RAM and flash: taken up in `research.md`
- Whether it needs a constitution amendment or only a roadmap change: taken up in `decision.md`
