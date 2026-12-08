# Problem Definition: A board of one's own, described next to the manifest

- **Slug**: own-board
- **Created**: 2026-12-08
- **Inputs used**: intake.md, research.md

## Problem Statement

An author whose microcontroller is not one of the three boards Caravan ships cannot name it in a
manifest without changing Caravan itself: checking out the source, installing it in editable
mode and adding a file to the package. So the board does not travel with the project, the
released package cannot be used as it is, and the cheap fallback of naming the nearest shipped
board makes the fit check compare the model against the wrong numbers, without any warning.

## Affected Users & Stakeholders

- **Users**: model authors targeting a part Caravan does not ship (e.g. another STM32, an nRF52, an
  RP2040). They cannot get a fit check or an export for their real part from a released install.
  [source: research, "Users & Demand"; the named parts are illustrative, NEEDS CLARIFICATION: which
  parts real authors use]
- **Users**: the embedded firmware developer in the joint review. Their board and its memory are
  facts they know better than Caravan does. [source: review 2026-11-16, §3.7, §3.8]
- **Users**: authors of `caravan init`, whose optional "a board of one's own" question has nowhere
  to lead but a how-to. [source: review §3.6/§3.7]
- **Stakeholders**: the owner, who decides the Principle XII amendment (b) (may `init` write a board
  file) and whether a manifest field is worth a schema version (Principle IX).
- **Stakeholders**: the sister assessment `board-memory-figures`, which shares the board schema.
- **Stakeholders**: the mobility model zoo, which pins Caravan versions and would carry project
  boards in its model directories. [ASSUMPTION]

## Goals

- An author can target a board Caravan does not ship, from a released install, by putting one
  board description file into their project.
- That board passes the same validation and the same gates as a shipped one (Principle VII), in
  every verb that reads boards: `validate`, `boards`, `build` (fit check), `export`, `init`.
- A run stays reproducible: the board data used is part of what decides cache reuse and is
  recorded in the run report (Principle III).
- Every report says where a board came from, shipped or project, so a reader can tell a
  Caravan-reviewed description from the author's own (Principle IV's spirit: provenance travels
  with the number).
- The manifest and its board move together, like the manifest and its data.

## Non-Goals

- Which memory figures a board carries (usable RAM, largest block, arena estimate): that is
  `board-memory-figures`.
- `init` *writing* a board file: needs amendment (b) of Principle XII. This assessment does not
  presume it.
- A board catalogue, a download of boards or a shared online registry.
- Adding new shipped boards.
- Changing what the fit check computes or how verdicts are labelled.
- Kernel library descriptions (`targets/kernels/*.yaml`) supplied by the project. `accel` stays
  limited to the libraries Caravan ships.
- The v0.2 hardware requirement record. It will resolve against whatever board set this defines,
  but it is not built here.

## Success Metrics

- With a released wheel and no checkout, a manifest naming a project board passes
  `caravan validate`, is listed by `caravan boards` (in that project), and runs through `build`
  and `export` with the board's own figures. (baseline: impossible; rule B-1 refuses it)
- Editing a value in the project board file makes the next run recompute `fit` and `export`
  instead of reusing the cache. (baseline: not applicable today; with naive loading it would reuse
  a stale result)
- A broken project board file fails with the same rule IDs (S-1, E-1, identifier = file name) as a
  broken shipped one. (baseline: holds for shipped boards only)
- The run report and the export documentation name the board's source (shipped or project path),
  together with its fingerprint. (baseline: identifier only)
- No change to framework code is needed for a new project board (Principle VII). No new dependency
  (Principle XII). (baseline: holds)

## Cost of Inaction

Only three microcontrollers are usable without forking Caravan. Every other author either forks,
waits for a pull request to be merged and released, or picks the nearest shipped board and gets a
fit verdict for hardware they do not have. The last of these is a quiet wrong answer, which is
what the project's principles are written against. `init`'s board question has nowhere to go. The
v0.2 requirement record will resolve against a board set that cannot grow without a release.
Nothing breaks. The scope promised by Principle II simply stays out of reach for most parts.

## Open Questions

- [NEEDS CLARIFICATION: convention (a `boards/` directory next to the manifest) or a manifest field
  naming the file or directory (`caravan/v0.4`)? Principle I vs. Principle IX trade-off.]
- [NEEDS CLARIFICATION: a project board with a shipped identifier: shadow it or refuse it?]
- [NEEDS CLARIFICATION: may `init` write the board file (amendment (b) of Principle XII)? It is an
  owner decision and is not needed for the core of this capability.]
- [NEEDS CLARIFICATION: is there a named model or board that needs this now (Principle X)?]
- [NEEDS CLARIFICATION: does `caravan boards` without a manifest look for a `boards/` directory in the
  working directory, or only list shipped boards?]
