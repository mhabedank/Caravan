# Idea Research: A board of one's own, described next to the manifest

- **Slug**: own-board
- **Created**: 2026-12-08
- **Evidence confidence (overall)**: medium. The constraints in the code and the constitution are
  high and cited. Demand is one statement from a joint review with three reviewers and no
  recorded user request.

## Users & Demand

- The joint review of 2026-11-16 (§3.7) says: "Everyone wants it; adding a board today means editing
  the installed package (`targets/registry.py:52-56`)". "Everyone" means the three reviewers: a
  data scientist, a UX designer and an embedded firmware developer. It is a *stated* want of
  reviewers, not observed user behaviour. —
  [source: `specs/013-guided-manifest-setup/review-2026-11-16.md`, §3.7] (confidence: medium)
- The review's round 2 lists "'my own board' as a user-stated board file in the project" among the
  points all three agreed on. — [source: same file, appendix, round 2] (confidence: medium)
- The review's `init` design already has a slot for it: "up to three [extra questions] when the
  data calls for them (… a board of one's own)". Until the open question is decided, that option
  "points to the how-to". — [source: same file, §3.6/§3.7] (confidence: high)
- Only three boards ship (`esp32`, `s32k144`, `stm32h743`). An author whose part is not one of them
  cannot name it in `export.targets`: rule B-1 refuses an unknown board. —
  [source: `src/caravan/targets/boards/`, `src/caravan/manifest/schema/__init__.py:615-626`]
  (confidence: high)
- The how-to [Add a board](../../../docs/howto/add-a-board.md) is the only way in today. It needs a
  git checkout and an editable install (`pip install -e`), and the file goes into
  `src/caravan/targets/boards/`. An author with a released wheel cannot follow it without leaving
  that install. — [source: `docs/howto/add-a-board.md`, steps 1–2] (confidence: high)
- No issue, pull request or zoo model is recorded that names a board Caravan lacks. —
  [ASSUMPTION: no such record found under `specs/`, `docs/` or `.specify/`; the zoo was not
  searched] (confidence: low)

## Prior Art

- **Internal: the registry can already load a directory of board files.** `load_directory(path)`
  reads every `*.yaml` in a directory, checks each one against the full `BoardDescription` schema
  (rules S-1 and E-1) and checks that the identifier equals the file name. The docstring says it
  is an instance "so a test can load a directory of deliberately broken board files". —
  [source: `src/caravan/targets/registry.py`] (confidence: high)
- **Internal: manifest validation already accepts a board registry from outside.** `load()` takes
  `boards: BoardRegistry | None` and passes it down as the validation context; `_boards(info)`
  falls back to the shipped registry. — [source: `src/caravan/manifest/load.py:222-252`,
  `src/caravan/manifest/schema/__init__.py:101-104`] (confidence: high)
- **Internal gap: the stages do not use that registry.** `fit` and `export` call
  `default_registry()` directly. With today's code, a board accepted by validation through an
  injected registry would be missing at `fit` and `export`. In `export` that path is marked
  `pragma: no cover` because B-1 "refuses an unknown board first". —
  [source: `src/caravan/stages/fit.py:117`, `src/caravan/stages/export.py:269-273`]
  (confidence: high)
- **Internal gap: the cache key does not cover board data.** The key is the tool version, the
  projection of the manifest fields the stage reads (`export.targets` holds identifiers only) and
  the dataset version. A shipped board changes only with the tool version, so it is covered. A
  board file in the project is not: editing its `ram_kb` would let `fit` and `export` reuse a
  stale result. That is Principle III's "silent incorrect answer". —
  [source: `src/caravan/stages/cache.py:1-12, 42-61`, `src/caravan/stages/fit.py:29`]
  (confidence: high)
- **Internal: the constitution anticipates third-party boards.** Principle VII: "Where a third
  party supplies a board description or template, it MUST pass the same validation and the same
  gates as a built-in one", and "Adding a board MUST NOT require changes to framework code". —
  [source: `.specify/memory/constitution.md`, Principle VII] (confidence: high)
- **Internal precedent for "next to the manifest":** `dataset.path` is "relative to the manifest,
  so a manifest and its data move together". — [source: `src/caravan/manifest/schema/__init__.py:128`,
  `src/caravan/data/fingerprint.py:164`] (confidence: high)
- **External: other embedded tools let a project add a board without changing the tool.**
  PlatformIO reads custom board JSON files from a `boards/` directory in the project. Zephyr takes
  extra board roots (`BOARD_ROOT`) next to the application. The Arduino IDE reads extra board
  definitions from the sketchbook's `hardware/` folder. In all three the project ships the board
  description and the tool's own list stays as it is. —
  [ASSUMPTION: from general knowledge of these tools, not fetched for this assessment]
  (confidence: medium)

## Market & Context

- **What authors do today:** fork or check out Caravan and add a file to the package (the
  how-to), or name the nearest shipped board and accept a fit check against the wrong numbers.
  The second path is silent and wrong. — [source: `docs/howto/add-a-board.md`; the second path is
  an ASSUMPTION about behaviour] (confidence: medium)
- **The cost of doing nothing:** Principle II puts every microcontroller target in scope, but
  only three boards are usable without a fork. Every new board becomes either a pull request to
  the core or a private fork, which is what Principle VII ("growth costs a data file rather than a
  pull request to the core") is meant to prevent. — [source: constitution, Principles II and VII]
  (confidence: high)
- **Context: the roadmap orders this before `board-memory-figures` and v0.2.** The v0.2 item
  "Hardware requirement record, resolved against the board descriptions" will resolve against
  whatever board set exists. A project board directory decides what that set is. —
  [source: `docs/roadmap.md`, v0.1 and v0.2 tables] (confidence: high)

## Data & Constraints

- **Principle XII (`init` bounds):** `init` "writes one new manifest and nothing else". The review
  names amendment (b): "whether `init` may write a board file next to the manifest". So writing a
  board file from `init` needs an amendment. Reading one does not. —
  [source: constitution, Principle XII; review §5 item 2(b)] (confidence: high)
- **Principle IX (manifest contract):** a manifest field that points to a board file or directory
  is a schema change, which means a new schema version (current: `caravan/v0.3`) and a change
  note. A fixed convention, such as a `boards/` directory next to the manifest, needs no new field
  but is an implicit input. — [source: constitution, Principle IX;
  `src/caravan/manifest/version.py:16`] (confidence: high)
- **Principle I (manifest is sufficient):** "the manifest … MUST be sufficient to run the
  pipeline". This holds for a file the manifest names. Whether a directory found by convention
  also counts is a question for the spec. —
  [source: constitution, Principle I] (confidence: high that the question exists; its answer is
  open)
- **Principle IV (labels):** a board file states datasheet facts with sources (rule S-1). The fit
  verdict is `estimated` for every board. A board from the project adds no new kind of number. It
  adds a new *provenance*: the author's file instead of the shipped one. —
  [source: constitution, Principle IV; `docs/howto/add-a-board.md`, "Result"] (confidence: high)
- **Principle III (reproducibility):** the run report and the cache key must record the board
  data used, not only its identifier; see the cache gap above. —
  [source: constitution, Principle III; `src/caravan/stages/cache.py`] (confidence: high)
- **Identifier collisions:** board identifiers are global (`[a-z0-9][a-z0-9-]*`, equal to the file
  name). A project file named `esp32.yaml` would either shadow the shipped board or be refused. No
  rule exists today. — [source: `src/caravan/targets/schema.py`, `registry.py`] (confidence: high)
- **Docs reference check:** a board contributed to Caravan must be listed in
  `docs/ref/boards.md` and `docs/ref/compatibility.md`, or the reference check fails. A project
  board is outside that check by nature. — [source: `docs/howto/add-a-board.md`, note]
  (confidence: high)
- **Dependency budget:** no new dependency is needed. YAML reading and the schema already exist. —
  [source: `src/caravan/manifest/_yaml.py`, `targets/registry.py`] (confidence: high)

## Boundary with `board-memory-figures`

The sister assessment `board-memory-figures` decides *which memory figures* a board description
carries: usable RAM, the largest contiguous block and the arena estimate. This assessment decides
*where a board description may come from*. A board of one's own uses whatever schema the shipped
boards use at the time. If `board-memory-figures` adds fields, a board of one's own carries them
under the same rules. Neither depends on the other being built first. Both touch
`targets/schema.py`, so the two specs must not change it in conflicting ways. — [source: the two
intakes] (confidence: high)

## Evidence Against the Idea

- **Thin demand evidence.** The want comes from one review with three reviewers. No user, issue or
  zoo model is on record asking for a specific missing board. —
  [source: review §3.7; ASSUMPTION for the absence] (confidence: medium)
- **A cheaper alternative exists:** contributing the board to Caravan as a pull request. That
  costs the author a review cycle, but the board then reaches everyone and passes the reference
  check. Principle X ("built for real models") warns against building for a hypothetical author. —
  [source: `docs/howto/add-a-board.md`; constitution, Principle X] (confidence: medium)
- **The real cost is not the file loading but its consequences:** threading one registry through
  validation, `fit`, `export`, `init` and `boards`; putting board content into the cache key; a
  collision rule; and labelling the board's provenance in reports. Each is small, but the change
  touches the run's correctness, not only convenience. — [source: the gaps above]
  (confidence: high)
- **Schema churn risk:** if a field is added to the manifest now and `board-memory-figures` then
  changes the board schema, authors edit both files twice before 1.0.0. Principle IX allows that
  but does not make it free. — [ASSUMPTION] (confidence: medium)

## Gaps & Open Questions

- [NEEDS CLARIFICATION: is a board of one's own found by convention (a `boards/` directory next to
  the manifest) or named in the manifest (a new field, so `caravan/v0.4`)?]
- [NEEDS CLARIFICATION: may a project board reuse a shipped identifier (shadowing), or is that
  refused?]
- [NEEDS CLARIFICATION: may `init` write a board file? That needs the Principle XII amendment (b),
  an owner decision.]
- [NEEDS CLARIFICATION: what in the joint review prompted it. The intake's question is answered in
  part: §3.7 says adding a board means editing the installed package. Which board, if any, was
  meant is not recorded.]
- [NEEDS CLARIFICATION: is there a named model or board (Principle X) that needs this now?]

## Sources

- `specs/013-guided-manifest-setup/review-2026-11-16.md` (repository file; policy: local, read-only)
- `.specify/memory/constitution.md` (repository file)
- `docs/roadmap.md`, `docs/howto/add-a-board.md` (repository files)
- `src/caravan/targets/registry.py`, `src/caravan/targets/schema.py`,
  `src/caravan/manifest/load.py`, `src/caravan/manifest/schema/__init__.py`,
  `src/caravan/stages/fit.py`, `src/caravan/stages/export.py`, `src/caravan/stages/cache.py`
  (repository files)
- `.specify/assessments/board-memory-figures/intake.md` on branch
  `claude/assess-board-memory-figures` (repository file)
- PlatformIO, Zephyr, Arduino board-definition mechanisms: not fetched; recorded as ASSUMPTION
  (policy: no fetch)
