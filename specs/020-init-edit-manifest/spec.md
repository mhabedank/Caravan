# Feature Specification: `caravan init` Edits an Existing Manifest, Exactly or Not at All

**Feature Branch**: `claude/spec-020-init-edit-manifest`

**Created**: 2026-12-08

**Status**: Draft

**Input**: Handoff from the assessment "init-edit-manifest" (verdict **go**, Option B, decided
2026-12-08; `.specify/assessments/init-edit-manifest/decision.md`). In short (German, as given):

> Wer schon ein Manifest hat, bekommt für Änderungen keine Hilfe von `init` (Datenprofil,
> Vorschläge, Speicher pro Board), ohne seine Kommentare und sein Layout zu verlieren.
> `--overwrite` ersetzt die ganze Datei. Ansatz „exakt oder ablehnen“: `init` öffnet ein
> bestehendes Manifest und die Daten, die es nennt, zeigt es so, wie Feature 015 einen Vorschlag
> zeigt, und der Autor passt nur die Punkte an, nach denen `init` ohnehin fragt. Nur Zeilen mit
> geänderten Werten ändern sich, alle anderen Bytes bleiben gleich. Eine Datei, die sich nicht
> exakt reproduzieren lässt, wird mit Grund und nötiger Handkorrektur abgelehnt, nie
> umformatiert.

*In short: let `init` help with a change to a manifest the author already wrote, and change
nothing in that file but the values the author changed — or refuse the file and say why.*

## Context

Feature 013 built `caravan init`; feature 015 (merged 2026-12-08, constitution v4.5.0) rebuilt it
around one proposal: `init` reads the data, shows every item of the manifest at once with a
certainty and a reason, the memory per board, and offers accept, adjust or stop. Both write new
files only. Feature 013, FR-026, put editing out of scope and onto the roadmap ("adding a column,
changing a board, while keeping the author's comments and layout"); Principle XII says `init`
"never edits an existing manifest" and that editing "would need its own amendment".

Today an author who wants `init`'s help for a later change has two ways, both poor: replace the
file with `--overwrite`, which drops every comment and hand edit (each shipped example carries
8–13 comment lines `init` does not write), or run `init` to a scratch file and copy the part
across by hand.

The assessment measured what the library Caravan already uses for YAML can keep
(`.specify/assessments/init-edit-manifest/research.md`, 2026-12-08):

- Loading and writing an unchanged example gives the same bytes for all four manifests in
  `examples/`, provided the indentation is detected per file.
- Changing one value and appending one list item changes exactly those two lines.
- Kept: blank lines, anchors and aliases, single and double quotes, flow lists, comment lines
  inside a mapping.
- **Not kept**: Windows line endings (every line changes), a `---` document start marker
  (dropped), mixed indentation (normalised), trailing whitespace (stripped).
- **Comment ownership**: a comment line above a key is held by the key *before* it; removing a key
  naively deletes its neighbour's comment or leaves its own orphaned.

The owner decided on 2026-12-08: editing is needed in v0.1; "keeping comments and layout" means
"refuse what cannot be kept exactly"; start minimally invasive, with only the fields `init` asks
about; the amendment is approved in the shape given under Constitution below.

### What this feature changes in features 013 and 015

It **replaces** feature 013, FR-026 (create only). It **extends** feature 015: the proposal view,
the "adjust" step, the options, `--yes`, `--json` and the rules for running without a person are
reused unchanged for an existing manifest. Everything 013 and 015 require of a *new* manifest
still holds.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a board to a commented manifest (Priority: P1)

An author has `picket-mlp.yaml`, written and commented by hand. They want to know whether the
model fits a third board and, if it does, add it. They run `caravan init picket-mlp.yaml --edit`.
`init` reads the manifest and the data it names, and shows the manifest as a proposal: every item
`init` knows, its current value, and the memory per board. The author chooses "adjust", picks the
boards, adds one, sees the memory line for the new board, accepts, and sees the lines that will
change. `init` validates the result and replaces the file. The file now differs from the old one
in the one line that lists the boards; every comment, blank line and quote is where it was.

**Why this priority**: changing a board is one of the two changes on record (feature 013, FR-026)
and the smallest complete slice: open, exactness check, show, adjust one item, validate, replace.

**Independent Test**: on a copy of each manifest in `examples/`, add one registered board through
`init --edit`; compare the old and the new file line by line.

**Acceptance Scenarios**:

1. **Given** a valid manifest of the current schema version that `init` can reproduce exactly,
   **When** the author adds a board and accepts, **Then** the file differs only in the line or
   lines that list the boards, and the new file passes `validate`.
2. **Given** the same manifest, **When** the author opens it and accepts without changing
   anything, **Then** the file is not written at all, and `init` says that nothing changed.
3. **Given** the author changed a board, **When** validation of the edited manifest fails,
   **Then** the original file is left byte for byte as it was, and the findings are shown as
   `validate` shows them.
4. **Given** the proposal view of an existing manifest, **When** it is shown, **Then** each item
   says that its value comes from the manifest, and items `init` does not edit are not offered
   under "adjust".

---

### User Story 2 - Add or remove an input column, with `init`'s help (Priority: P1)

The author's data gains a column. They run `caravan init model.yaml --edit`. `init` profiles the
data the manifest names and marks the column no input feature reads yet, with its proposed type
and reason, as feature 015 proposes it for a new manifest. The author adds it. Because a new
column can change what fits — the window, the template's parameters, the budget — `init` shows
those items again with a new proposal where the data suggests one, marked "to be checked", and the
author accepts or keeps each one. The written file has one new input feature, written in the style
of its neighbours, and changed lines only where the author accepted a change. Removing a column
works the same way and takes the column's own comment with it, and nothing else.

**Why this priority**: the other change on record (feature 013, FR-026), and the one where
`init`'s data profile helps most.

**Independent Test**: on a copy of each tabular example with a column added to its data, add the
column through `init --edit`; then remove an existing column; compare files line by line.

**Acceptance Scenarios**:

1. **Given** the data has a column no input feature names, **When** the manifest is opened,
   **Then** that column is shown with its proposed type, its certainty and its reason, and is not
   added unless the author adds it.
2. **Given** the input features are written in flow style (`{name: b0, type: number}`), **When** a
   column is added, **Then** it is written in flow style after the last input feature; **Given**
   the last input feature is written in block style, **Then** the new one is block style.
3. **Given** a column was added, **When** the window, the template's parameters or the budget
   would be proposed differently now, **Then** each such item is shown with its current and its
   proposed value, marked to be checked, and its value changes only if the author accepts that
   proposal for that item.
4. **Given** an input feature with a comment line directly above it, **When** the author removes
   it, **Then** the feature's lines and that comment line go, and every other line, including the
   comments of the features before and after it, stays byte for byte.

---

### User Story 3 - A file that cannot be kept exactly is refused, never reformatted (Priority: P1)

An author's manifest has Windows line endings, or starts with `---`, or mixes indentation, or has
spaces at the end of a line. They run `caravan init model.yaml --edit`. Before showing anything to
change, `init` checks that it can write the file back exactly as it is. It cannot, so it refuses:
it names the reason, the first line affected, and the hand edit that makes the file editable (for
example: "convert the line endings to LF" or "remove the `---` on line 1"). The file is not
touched.

**Why this priority**: this is the promise that makes editing acceptable under Principle IX — a
file is either kept exactly or left alone. Without it, Stories 1 and 2 could silently reformat.

**Independent Test**: for each measured case and for a corpus of hand-written variants of the
examples, run `init --edit` with a change given as an option; every file is either edited with
only the changed lines differing, or refused with a reason and left unchanged.

**Acceptance Scenarios**:

1. **Given** a manifest with any of the four measured cases (Windows line endings, a `---`
   marker, mixed indentation, trailing whitespace), **When** `init --edit` opens it, **Then** it
   refuses, naming the case, the first affected line and the hand edit, and writes nothing.
2. **Given** a manifest that differs after an unchanged write-back for a reason not in that list,
   **When** it is opened, **Then** it is refused, naming the first line that would change.
3. **Given** a manifest that declares another schema version than the one this build implements,
   **When** it is opened, **Then** it is refused exactly as `validate` refuses it, naming the
   implemented version and the change note.
4. **Given** a manifest that does not pass `validate`, **When** it is opened, **Then** it is
   refused with `validate`'s findings and the advice to fix them by hand first.

---

### User Story 4 - The same edit without a terminal (Priority: P2)

A script or a coding agent changes a manifest with `init`, without a person:
`caravan init model.yaml --edit --board esp32 --board stm32h743 --yes`. The changes come as the
same options `init` already takes for a new manifest. Without `--yes`, `init` writes nothing,
shows the lines that would change and names the option that writes them. With `--json` the result
is one document that also lists the changed lines.

**Why this priority**: every `init` answer must be givable up front (Principle XII), and it is
how the exactness promise is tested. It follows Stories 1–3.

**Independent Test**: run each example edit of Stories 1 and 2 with options only, with and
without `--yes` and `--json`, with standard input closed.

**Acceptance Scenarios**:

1. **Given** no terminal and no `--yes`, **When** `init --edit` gets changes as options, **Then**
   it writes nothing, shows the lines that would change, exits with the usage code and names
   `--yes`.
2. **Given** `--yes`, **When** a change ripples into the window, the parameters or the budget,
   **Then** those items keep their current values unless they are given as options, and each
   rippled proposal is listed with the option that sets it.
3. **Given** `--json`, **When** the run writes, refuses or only shows, **Then** standard output
   holds one document of the same shape as feature 015's, with the changed lines added.
4. **Given** the same manifest and the same options, **When** the edit runs in a terminal and with
   `--yes`, **Then** the written files are byte-identical.

### Edge Cases

- **`--edit` on a file that does not exist**: refused, naming the path and saying that `init`
  without `--edit` creates a new manifest.
- **An existing file without `--edit`**: unchanged from feature 015 — refused unless `--overwrite`
  confirms replacing it. `--edit` and `--overwrite` together are refused as contradictory.
- **The file changes on disk while `init` runs**: before replacing, `init` compares the file with
  the bytes it read; if they differ, it writes nothing and says so.
- **The data the manifest names is missing or unreadable**: the manifest is still opened; items
  that need the data profile (input columns, the window, the output's type and normal value) are
  shown with their current values but not offered under "adjust", and the reason is shown.
  `--dataset` points the edit at other data and changes the `dataset` line.
- **Image or frame inputs**: shown read-only and carried through unchanged; items that need a
  tabular profile are not offered; boards, quantization, budget, template, parameters and name
  stay editable.
- **Several output features**: only the first is editable, as `init` asks about one output; the
  others are carried through unchanged.
- **A value changed to the same value**: not a change; the line is not written.
- **A field `init` does not ask about** (`trainer`, `random_seed`, `preprocessing.split`,
  `export.formats`, `export.representative_samples`, `export.test_windows`, `model.version`, …):
  shown as carried through, never changed.
- **Removing the last board or the last input feature**: allowed only if the result validates;
  otherwise refused before writing, as any edit that fails validation.
- **Anchors and aliases**: an aliased value is not offered under "adjust" (changing it would
  change every place that uses it); the reason is shown.
- **Interrupted run** (Ctrl-C, a crash): the original file is either unchanged or fully replaced,
  never partial; no temporary file is left beside it.
- **`--agents-md` with `--edit`**: as in feature 015 — written only after the manifest validates,
  never over an existing `AGENTS.md`.

## Requirements *(mandatory)*

### Functional Requirements

**Opening an existing manifest**

- **FR-001**: `init` MUST edit an existing manifest only on the author's explicit request, given as
  `--edit` together with the manifest's path. Without `--edit`, an existing file is handled as in
  feature 015. `--edit` together with `--overwrite` MUST be refused.
- **FR-002**: Before showing anything to change, `init` MUST refuse a manifest that declares a
  schema version other than the one this build implements, or none, with the same message
  `validate` gives (Principle IX).
- **FR-003**: Before showing anything to change, `init` MUST refuse a manifest that does not pass
  `validate`, showing `validate`'s findings.
- **FR-004**: Before showing anything to change, `init` MUST check that writing the manifest back
  unchanged gives exactly the bytes it read. If not, it MUST refuse and write nothing.
- **FR-005**: A refusal under FR-004 MUST name the cause, the first line affected and the hand
  edit that removes the cause. The causes measured in the assessment — Windows line endings, a
  document start marker `---`, mixed indentation, trailing whitespace — MUST each be named as
  such; any other cause MUST be reported as "line N would change", with the line.
- **FR-006**: `init` MUST NOT reformat, normalise or convert any part of a file, in any mode, under
  any option.

**Showing and adjusting**

- **FR-007**: `init` MUST read the data the manifest names (relative to the manifest's directory)
  and show the manifest as feature 015 shows a proposal — one line per item, the memory per board —
  with each item's value taken from the manifest and marked as such.
- **FR-008**: The editable items MUST be exactly those `init` asks about for a new manifest: the
  dataset, the boards, the quantization, the first output feature's name, type, normal value and
  budget, the input features, the window, the template, its parameters and the model's name.
  Every other field MUST be carried through unchanged and MUST NOT be offered under "adjust".
- **FR-009**: Data columns no input feature reads MUST be shown with the type `init` proposes for
  them, its certainty and reason, as feature 015 does; they MUST NOT be added unless the author
  adds them.
- **FR-010**: "Adjust" MUST work as in feature 015 (FR-010 there), restricted to the editable
  items.
- **FR-011**: When a change makes `init` propose a different value for another editable item (the
  window, the template's parameters, the budget, among others), that item MUST be shown with its
  current and its proposed value, marked to be checked. Its value MUST change only if the author
  accepts that proposal for that item, or gives the item as an option. `--yes` MUST NOT accept a
  rippled proposal.
- **FR-012**: Before the decision, `init` MUST show the lines that will change, as removed and
  added lines with their line numbers.
- **FR-013**: If the edits leave every value as it was, `init` MUST NOT write and MUST say that
  nothing changed (exit code for success).

**Writing**

- **FR-014**: In the written file, only these lines MAY differ from the file read: the lines that
  carry a changed value; the lines of an added item; the lines of a removed item together with its
  own comment lines (FR-016). Every other byte MUST be kept.
- **FR-015**: An added input feature MUST be written after the last input feature, in the style
  (flow or block, indentation, quoting) of that last feature. An added board MUST be appended to
  the boards list in the list's style.
- **FR-016**: A removed item MUST take with it its own trailing comment and the comment lines
  directly above it with no blank line in between, and nothing else; the comments of its
  neighbours MUST stay byte for byte.
- **FR-017**: An aliased value (YAML anchor and alias) MUST NOT be offered under "adjust".
- **FR-018**: The edited manifest MUST pass `validate` before it replaces the file. If it does
  not, the file MUST stay unchanged and the findings MUST be shown.
- **FR-019**: The replacement MUST be atomic: after any interruption the file is either the old or
  the new one, and no temporary file remains beside it.
- **FR-020**: Before replacing, `init` MUST check that the file still holds the bytes it read; if
  not, it MUST write nothing and say that the file changed meanwhile.

**Without a person**

- **FR-021**: Every editable item MUST be changeable by the option feature 015 has for it, with the
  same meaning: `--board` (repeatable) gives the whole list of boards, `--input <column>=<type>`
  adds or retypes one input feature and `--input <column>=-` removes it, and so on.
- **FR-022**: Feature 015's rules for running without a person apply unchanged (FR-012 to FR-017
  there): no question without a terminal; without `--yes`, nothing is written, the changed lines
  are shown and the usage code is returned, naming `--yes`.
- **FR-023**: With `--json`, the document MUST have feature 015's shape (FR-021 to FR-023 there),
  plus the edited file's changed lines and, for a refusal under FR-004, the cause and line.
- **FR-024**: The same manifest, data and changes MUST give byte-identical files in a terminal and
  with `--yes`.

**Bounds**

- **FR-025**: The feature MUST NOT add a runtime dependency or an extra, and MUST NOT change how
  `validate`, `render` or any stage loads a manifest.
- **FR-026**: `init` MUST accept exactly the schema version this build implements at merge time —
  `caravan/v0.3` today, or the version feature 017 sets if that merges first.
- **FR-027**: Principle XII MUST be amended before the feature is released, in the shape under
  Constitution below.

**Out of scope**

- **FR-028**: Out of scope: fields `init` does not ask about (carried through unchanged);
  migrating a manifest of another schema version; setting up image or frame inputs; reformatting;
  a full-screen interface; any change to how stages load a manifest.

### Key Entities

- **Source manifest**: the bytes of the file as read, kept to check exactness (FR-004) and to
  detect a change on disk (FR-020).
- **Item**: as in feature 015, with one more source — **manifest** — for a value read from the
  file. An item is editable (FR-008) or carried through.
- **Rippled proposal**: a new proposal for an item that a change to another item caused; shown
  with the current value, marked to be checked, never applied unasked (FR-011).
- **Change set**: the lines that will differ between the source and the edited manifest, shown
  before the decision (FR-012) and in the JSON document (FR-023).
- **Refusal**: the cause, the first line affected and the hand edit (FR-005), or `validate`'s
  findings (FR-002, FR-003, FR-018).

## Constitution

The principles this feature touches, and how it complies.

- **XII. Small Core, Few Dependencies** — *must the constitution be amended?* **Yes, one MINOR
  amendment, approved by the owner on 2026-12-08.** The `init` bullet's last point, "it never edits
  an existing manifest. Editing one while keeping the author's comments and layout is a different
  capability and would need its own amendment", is replaced by bounds of this shape:
  - it edits an existing manifest only on the author's explicit request (`--edit`);
  - it changes only the values the author asked to change, among the fields it asks about for a
    new manifest; every other byte of the file is kept, or the file is refused with the reason and
    the hand edit, never reformatted;
  - the edited manifest passes `validate` before it replaces the file, and the replacement is
    atomic.

  No verb is added (`--edit` is an option), no runtime dependency and no extra.
  **Version number**: main stands at 4.5.0 after feature 015; feature 016 (ci-train-on-main) also
  carries a MINOR amendment. The number — 4.6.0 or 4.7.0 — is fixed when this branch is rebased
  before merging, by the state of main then.
- **IX. Manifest Contract** — "the framework MUST NOT rewrite the user's file" stays in force for
  every load and every stage; FR-025 keeps loading unchanged. A sentence MAY name `init`'s explicit
  edit under Principle XII as outside that clause. A manifest of another version is refused as
  `validate` refuses it (FR-002); no migration.
- **I. Declarative Manifest** — the author's file stays the one source; nothing is written beside
  it but what feature 015 already allows.
- **IV. Measured, Emulated or Estimated** — the memory per board keeps its label, estimated before
  building (feature 015, FR-006).
- **V. Budgets Are Gates** — `--yes` skips no check; a changed budget is the author's, and a
  rippled budget proposal is never applied unasked (FR-011).
- **VI. The Data Is the Author's** — `init` asks only what a stage reads, as before.
- **VII. Targets and Templates Are Data** — boards and templates still come from the registries.
- **XI. No Claude in Model Learning** — proposals come from rules, as in feature 015.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: For every manifest in `examples/` and every editable item that applies to it, an
  edit of that item changes only the lines FR-014 allows; every other line is byte-identical.
- **SC-002**: On a corpus of at least 30 manifests — the examples plus hand-written variants that
  cover each measured cause, comments in every position, flow and block styles, quotes, anchors —
  100% are either edited within FR-014 or refused with a cause; 0 are written with any other line
  changed.
- **SC-003**: 100% of edited manifests pass `validate` before `init` reports success; 100% of
  edits that fail validation leave the original file byte-identical.
- **SC-004**: The number of direct runtime dependencies and of extras is the same before and after
  the feature.
- **SC-005**: Adding one board to a manifest takes at most 4 answers in a terminal, the decision
  included; adding one suggested column with every rippled proposal kept takes at most 5.
- **SC-006**: Without a terminal, 100% of runs end without waiting for input, each within 5 seconds
  on the shipped examples.
- **SC-007**: The same manifest, data and changes give byte-identical files in a terminal and with
  `--yes`.

## Assumptions

These are the defaults this draft takes for the questions the assessment left open; each is to be
confirmed with the owner in `/speckit-clarify`.

- **Owner's answer 4 ("minimal invasiv und komplex")** is read as: only the fields `init` asks
  about are editable, all others are carried through (FR-008). Wider coverage is a later feature.
- **Comments on removal**: a removed item takes its own trailing comment and the comment block
  directly above it (no blank line between); the neighbours keep theirs (FR-016). The alternative
  — refusing to remove an item that has a comment — is safer but blocks the change on record.
- **Style and position of an inserted item**: after the last sibling, in the last sibling's style
  (FR-015). `picket-mlp.yaml` mixes block and flow input features, so "refuse when siblings
  disagree" would refuse the main example.
- **Rippled proposals**: shown with the current value, accepted one by one, never by `--yes`
  (FR-011). Keeping the author's value is the default because it is already in their file.
- **Test corpus**: at least 30 files, built from the examples by hand-written variation (SC-002);
  no external manifests exist yet.
- **`--edit` is the explicit request**: an option, not a verb (Principle XII fixes verbs only). A
  positional path to an existing file without `--edit` keeps feature 015's behaviour, so nothing
  edits a file by accident.
- **A manifest must validate before it is edited** (FR-003): an edit then cannot be blamed for
  findings it did not cause. Repairing a broken manifest stays a hand edit guided by `validate`.
- **Schema version coordination with feature 017 (own-board)**: 017 raises the schema to
  `caravan/v0.4`. Whichever merges first sets the version; `init --edit` accepts the version the
  build implements (FR-026). If 017 adds a field `init` asks about, that field becomes editable
  only through a later change; otherwise it is carried through.
- **No new dependency**: the YAML library Caravan already uses keeps the bytes in its round-trip
  mode (measured in the assessment); indentation is detected per file.
- **Roadmap**: the row "Editing an existing manifest with `caravan init`" moves to in progress; the
  Release session writes the roadmap, asked through the session "Features".
- **Output stays English**, like the rest of Caravan.
