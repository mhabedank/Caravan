# Feature Specification: A Board of One's Own, Next to the Manifest

**Feature Branch**: `claude/017-own-board`

**Created**: 2026-12-08

**Status**: Draft

**Input**: Handoff from "Assess: own-board", verdict **go**, Option B
(`.specify/assessments/own-board/decision.md`, draft PR #33). Spec number 017 handed out by
Features. A new manifest field names one or more board description files next to the manifest;
each passes the same validation as a shipped board, its identifier becomes valid in
`export.targets`, one combined board set reaches every command that reads boards, the board
content enters the cache key, and reports state where each board came from.

## Context

Caravan ships three board descriptions (`esp32`, `s32k144`, `stm32h743`). Rule B-1 refuses every
other name in `export.targets`. Principle VII promises that "a new target board MUST be added as one
declarative board description" and that a third-party board "MUST pass the same validation and the
same gates as a built-in one", but today the only place a description is read from is the installed
package. Three consequences:

- **A released install cannot target a fourth board.** The how-to (`docs/howto/add-a-board.md`)
  asks for a checkout and an editable install, because the board file must live inside the package.
  Someone who installed a release wheel has no supported way in.
- **The fallback is a wrong answer without a warning.** An author whose board is not listed names
  the nearest one. The fit check then compares the model with that board's RAM and flash and
  reports a verdict that is about a different part.
- **A changed board would be reused stale.** The stage cache key holds the tool version, the
  schema version, a projection of the manifest (where `export.targets` is a list of names) and the
  dataset version. The board's figures are not in it. For shipped boards this is harmless — they
  change only with the tool version. For a board file the author edits, it would mean a fit or
  export result computed against the old figures is reused silently (Principle III).

`caravan init` already asks "Which boards must the model run on?" and offers the shipped set; it
points at the how-to for anything else.

## Clarifications

### Session 2026-12-08

- Q: Which schema version does this feature introduce? → A: `caravan/v0.4`. `main` and the open
  feature 015 (PR #30) both implement `caravan/v0.3`. Whether the bump is shared with the sister
  items `board-memory-figures` and `init-edit-manifest` is for Features to order once their
  verdicts exist; until then this feature plans `v0.4` on its own (see Assumptions).
- Q: What is the new field called and where does it live? → A: `export.boards`, beside
  `export.targets`, whose identifiers it makes valid.
- Q: Does `caravan init` offer project boards in this feature? → A: No. `init` keeps offering the
  shipped boards and points at the how-to, which now describes the project path. It writes no board
  file.
- Q: Which named board or model drives this (Principle X)? → A: The NodeMCU (ESP8266), the board
  the zoo measured `pace-cnn` on and for which Caravan has no description. Its board file is the
  acceptance example.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Target a board Caravan does not ship (Priority: P1)

An author has a microcontroller that is not among the shipped boards. Working from a released
install, they write a board description file in their project, name it in the manifest, and put
its identifier in `export.targets`. `caravan validate` accepts the manifest, and `build` and
`export` judge and package the model against that board's figures.

**Why this priority**: This is the problem. Without it the feature delivers nothing.

**Independent Test**: In a clean environment with only the release wheel installed, create a
project with a manifest and a board file for a part not shipped, run `validate`, `build` and
`export`, and check that the fit verdict and the export documentation use the project board's RAM,
flash and accelerator.

**Acceptance Scenarios**:

1. **Given** a manifest that names a project board file `boards/nodemcu-esp8266.yaml` and lists
   `nodemcu-esp8266` in `export.targets`, **When** the author runs `caravan validate`, **Then** the
   manifest is accepted.
2. **Given** the same manifest without the board file named, **When** the author runs
   `caravan validate`, **Then** it is refused under B-1 at `export.targets[<index>]`, as today.
3. **Given** a project board with 64 KB of RAM and a model that needs 80 KB, **When** the author
   runs `caravan build`, **Then** the fit check reports the model does not fit that board, with the
   project board's figures, exactly as it would for a shipped board with those figures.
4. **Given** a manifest targeting both a shipped and a project board, **When** the author runs
   `caravan export`, **Then** the export is produced for both, each with its own board's figures.

---

### User Story 2 - A broken project board fails like a broken shipped board (Priority: P1)

An author makes a mistake in their board file: a missing source citation, an emulator platform
that does not exist, an identifier that differs from the file name, an unknown field. Caravan
refuses it with the same rule ID and the same kind of message a shipped board with that mistake
would get, pointing at the file.

**Why this priority**: Principle VII requires the same validation and the same gates. A project
board that passes with less checking would make the fit verdict as untrustworthy as the fallback
this feature replaces.

**Independent Test**: For each board rule (S-1, E-1, the identifier rule, unknown fields, value
ranges), take a valid board file, introduce one fault, name it in a manifest, run `validate`, and
compare the rule ID and the reported location with the same fault in a board loaded the shipped way.

**Acceptance Scenarios**:

1. **Given** a project board without a source for `ram_kb`, **When** the manifest is validated,
   **Then** it is refused under S-1, and the message names the board file.
2. **Given** a project board whose `board` value is `nodemcu` in a file named `nodemcu-esp8266.yaml`,
   **When** the manifest is validated, **Then** it is refused, saying the identifier must equal the
   file name.
3. **Given** a manifest naming a board file that does not exist, **When** it is validated, **Then**
   it is refused at the field path of that entry, naming the path that was looked for.
4. **Given** a project board file named `esp32.yaml`, **When** the manifest is validated, **Then**
   it is refused because `esp32` is a shipped board, and the message says shipped boards cannot be
   replaced from a project.

---

### User Story 3 - Editing the board file is never answered from a stale cache (Priority: P1)

An author runs `build` and `export`, then corrects their board's RAM in the board file and runs
again. The fit check and the export are recomputed against the new figures. An unchanged board file
lets the cached results be reused as before.

**Why this priority**: A stale reuse is a silent wrong answer (Principle III); the cache module
itself names this as the one place where approximately right is wrong.

**Independent Test**: Run `build` and `export` twice with an unchanged project board and confirm
the second run reuses fit and export; edit one figure in the board file, run again, and confirm
fit and export are produced anew while stages that do not read boards (data, train, quantize) are
still reused.

**Acceptance Scenarios**:

1. **Given** a completed run with a project board, **When** the board file is unchanged and the
   run is repeated, **Then** the fit and export results are reused.
2. **Given** a completed run, **When** any byte of the project board file changes, **Then** the
   fit and export results are recomputed.
3. **Given** a completed run, **When** the board file changes, **Then** data preparation, training
   and quantization are still reused (they do not read boards).

---

### User Story 4 - Reports say where each board came from (Priority: P2)

Someone reading a run report or an export's documentation can tell, for each target, whether its
figures came from a board Caravan ships or from a file in the project, and which version of that
file.

**Why this priority**: The fit verdict is only as good as the board figures. A reader who cannot
tell a datasheet-backed shipped board from an author's file cannot weigh the verdict (Principle
III, Principle IV).

**Independent Test**: Run a build and export with one shipped and one project board; check that
the run report and the export documentation name each board's origin, and for the project board
its path relative to the manifest and a fingerprint of the file content.

**Acceptance Scenarios**:

1. **Given** an export for a shipped board, **When** the reader opens the export documentation,
   **Then** the board is marked as shipped with the Caravan version that shipped it.
2. **Given** an export for a project board, **When** the reader opens the run report or the export
   documentation, **Then** the board is marked as a project board with its path and its fingerprint.
3. **Given** the same project board file on two machines, **When** both run, **Then** both report
   the same fingerprint.

---

### User Story 5 - See the boards a manifest can target (Priority: P2)

An author wants to check which boards their manifest can name before writing `export.targets`.
`caravan boards` lists the shipped set as today; given a manifest, it lists the combined set that
manifest sees, with each board's origin.

**Why this priority**: Every B-1 refusal promises a list of known boards; with project boards,
that list depends on the manifest, so the command must be able to show it.

**Independent Test**: Run `caravan boards` with no argument and with a manifest that names one
project board; the second listing contains the shipped boards and the project board, marked by
origin.

**Acceptance Scenarios**:

1. **Given** no argument, **When** the author runs `caravan boards`, **Then** the shipped boards are
   listed exactly as today.
2. **Given** a manifest naming a project board, **When** the author runs `caravan boards` with that
   manifest, **Then** the shipped boards and the project board are listed, each with its origin.
3. **Given** a manifest naming a broken project board, **When** the author runs `caravan boards`
   with it, **Then** the command fails with the same rule ID `validate` would report.
4. **Given** a B-1 refusal for a manifest that names project boards, **When** the author reads the
   message, **Then** the accepted values it lists include the project boards.

---

### User Story 6 - `caravan init` points at the project path (Priority: P3)

When `caravan init` asks which boards the model must run on, it offers the shipped boards as today.
For a board not in that list it points at the how-to, which now describes adding a board file next
to the manifest from a released install. `init` neither offers nor writes project boards in this
feature (clarified 2026-12-08).

**Why this priority**: The pointer already exists; only the page behind it changes.

**Independent Test**: Run `caravan init`, reach the board question, and check that the offered set
is the shipped set and that the pointer leads to the project path in the how-to.

**Acceptance Scenarios**:

1. **Given** any `init` session, **When** it asks for boards, **Then** it offers exactly the
   shipped boards and points at `docs/howto/add-a-board.md`.
2. **Given** any `init` session, **When** it ends, **Then** no board file has been written.

---

### Edge Cases

- **Same identifier twice in the project**: two named files with the same file name in different
  directories are refused, naming both paths.
- **The same file named twice** in the new field is refused, not silently de-duplicated (as CF-2
  does for `export.targets`).
- **A project board no target names** is still validated, so that a broken file is found when it
  is added, not when it is first used; it appears in `caravan boards <manifest>`.
- **A path that leaves the project directory** (`../shared/boards/x.yaml`) is resolved and read
  like `dataset.path` is; reports show it as written in the manifest.
- **An absolute path** is treated as `dataset.path` treats one.
- **A file that is not a mapping, or not readable YAML**, is refused at the field path of that
  entry with the reason.
- **An emulator platform that exists in Renode but is not in Caravan's list of known platforms** is
  refused under E-1, as for a shipped board. The author states `emulator: null` with the reason in
  `sources`; widening the list is a change to Caravan, outside this feature.
- **A manifest in `caravan/v0.3`** is refused, naming `caravan/v0.4` and the change note
  (Principle IX).
- **A board file that changes between `build` and `export`** in two separate invocations: each
  invocation reads the file as it is then; the export stage's key changes and the export documents
  the fingerprint it used.

## Requirements *(mandatory)*

### Functional Requirements

**The field and the schema**

- **FR-001**: The manifest MUST accept a new optional field that lists one or more board
  description files, each a path relative to the manifest file, resolved as `dataset.path` is. The
  field is `export.boards`, beside `export.targets`.
- **FR-002**: The schema version MUST become `caravan/v0.4`, with a change note in the manifest
  change log naming the new field and the edit an author makes (change `apiVersion`; nothing else
  is required of a manifest without project boards).
- **FR-003**: A manifest declaring any other version MUST be refused as today, naming
  `caravan/v0.4` and pointing at the change note.

**Validation of a project board**

- **FR-004**: Every named file MUST be validated by the same rules as a shipped board description:
  the board schema (fields, types, ranges, unknown fields refused), S-1, E-1, and identifier equal
  to file name. A failure MUST carry the same rule ID as for a shipped board.
- **FR-005**: A failure in a project board MUST name the board file's path as written in the
  manifest and the field path of its entry in the manifest, in addition to the location inside the
  board file.
- **FR-006**: A named file that does not exist or cannot be read MUST be refused at its field path,
  naming the resolved path.
- **FR-007**: A project board whose identifier equals a shipped board's identifier MUST be refused,
  with a rule ID documented in the rules reference; shipped boards cannot be replaced from a
  project.
- **FR-008**: Two named files with the same identifier, or the same file named twice, MUST be
  refused, naming the entries involved.

**One board set for every reader**

- **FR-009**: The boards a manifest can target MUST be the shipped boards plus its valid project
  boards. This one combined set MUST be what B-1 checks `export.targets` against, what the fit check
  reads, what the export stage reads, and what `caravan boards <manifest>` lists. No board reader
  may consult only the shipped set when a manifest is in hand.
- **FR-010**: The accepted values in a B-1 refusal MUST be the combined set of that manifest.
- **FR-011**: A board MUST be treated the same by the fit check and the export stage whatever its
  origin: same comparisons, same gates (Principle V), same outputs.

**Cache and provenance**

- **FR-012**: The cache key of every stage that reads board descriptions (today: fit and export)
  MUST include the content of each board it reads, so that any change to a project board file
  forces that stage to be recomputed.
- **FR-013**: Stages that do not read board descriptions MUST NOT have project board content in
  their key, so that editing a board does not retrain.
- **FR-014**: Each board MUST have a fingerprint: a content hash of its description file, stable
  across machines and independent of the path.
- **FR-015**: The run report MUST state, for every target, its origin (`shipped`, with the Caravan
  version, or `project`, with the path as written in the manifest and the fingerprint).
- **FR-016**: The export documentation MUST state the same origin information for every board it
  was produced for.

**Commands**

- **FR-017**: `caravan boards` without an argument MUST list the shipped boards as today.
- **FR-018**: `caravan boards` given a manifest MUST list that manifest's combined set, each entry
  marked with its origin; it MUST fail with the validation rule ID if a project board is invalid.
- **FR-019**: `caravan init` MUST NOT write board description files in this feature
  (Principle XII amendment (b) is the owner's decision) and MUST NOT offer project boards; it keeps
  offering the shipped set and pointing at the how-to.

**Documentation**

- **FR-020**: `docs/howto/add-a-board.md` MUST describe the project path first (a board file next
  to the manifest, from a released install), and keep contributing a board to Caravan as a note.
- **FR-021**: The reference MUST document the new field, the new rule(s), the origin in run report
  and export documentation, and the `caravan boards` argument.

**Bounds**

- **FR-022**: Adding a project board MUST NOT require a change to framework code, and this feature
  MUST NOT add a dependency (Principle VII, Principle XII).

### Key Entities

- **Board description**: the existing declarative record of a board (core, clock, RAM, flash,
  accelerator, interfaces, toolchain, emulator, sources). Unchanged by this feature.
- **Project board**: a board description read from a file the manifest names. Has an identifier
  (its file name), a path as written in the manifest, and a fingerprint.
- **Board origin**: `shipped` (with the Caravan version) or `project` (with path and fingerprint).
  Carried with each board into reports and export documentation.
- **Combined board set**: the shipped boards plus a manifest's project boards, with no two sharing
  an identifier. The single set every board reader consults for that manifest.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: With only the release wheel installed, a manifest with one project board validates,
  appears in `caravan boards <manifest>`, and completes `build` and `export`; the fit verdict and the
  export documentation show that board's RAM and flash figures (today: refused under B-1).
- **SC-002**: For every board rule exercised by the existing test suite for shipped boards, the
  same fault in a project board yields the same rule ID (100% agreement).
- **SC-003**: Changing one byte of a project board file causes fit and export to be recomputed in
  10 of 10 trials, and causes data, train and quantize to be reused in 10 of 10 trials.
- **SC-004**: Every run report and every export documentation for a run with project boards names
  the origin and fingerprint of 100% of its targets.
- **SC-005**: Adding a project board changes zero files under Caravan's source tree and adds zero
  dependencies.
- **SC-006**: Every manifest in the repository is at `caravan/v0.4` and validates.

## Assumptions

- **Schema version.** This feature plans `caravan/v0.4` on its own. If Features decides that
  `board-memory-figures` or `init-edit-manifest` share the bump, the version string in this spec
  changes and nothing else does. Features will be asked once those verdicts exist.
- **Board schema unchanged; split with Spec 018.** Features decided on 2026-12-08: Spec 018
  (`board-memory-figures`) owns the new board description fields (usable RAM, largest contiguous
  region, application flash, their S-1 coverage, whether they are required or optional). This
  feature owns the manifest field for project boards and the bump to `caravan/v0.4`. Project boards
  are checked by exactly the same board rules and so take over 018's fields without board-field
  logic of their own. Whichever of the two merges second rebases onto the other. Features passes on
  018's required-or-optional decision.
- **Fingerprint over bytes.** The fingerprint and the cache key use the file's bytes, so a change
  to a comment also recomputes fit and export. This is the cautious side of Principle III and costs
  seconds.
- **Shipped boards in the key.** Including shipped board content in the key is harmless (it changes
  only with the tool version, which is already in the key) and keeps one rule for all boards.
- **Driver (Principle X).** The owner named the NodeMCU (2026-12-08). The model is `pace-cnn`:
  the mobility model zoo measured it on an ESP8266, and the port in feature 007
  (`specs/007-release-0-1-0/tasks.md`, T035) records that Caravan has no board description for it.
  The NodeMCU board meant is the classic ESP8266 one (ESP-12E module). The ESP32-based
  "NodeMCU-32S" is already covered by the shipped `esp32`. A NodeMCU board file with sources per
  S-1 (no accelerated kernels, `emulator: null` with the reason) is the acceptance example.
  017 adds no shipped boards; the NodeMCU comes as a shipped board through Spec 021
  (`nodemcu-default-board`). Once 021 ships it, the acceptance example must not reuse its
  identifier (the collision rule, FR-007); the example's identifier is settled in the plan
  against 021's.
- **Out of scope**: `init` offering project boards; memory figures in the board schema (`board-memory-figures`); `init` writing a
  board file; project kernel libraries; replacing shipped boards; searching a directory for boards
  without a manifest; new shipped boards; a board catalogue; widening the list of known emulator
  platforms.
- **Board runs.** No physical board is needed; success is checked on the host. A board run with a
  project board, if the owner wants one, is recorded under `docs/ref/board-runs/` with labeled
  numbers (Principle IV).
