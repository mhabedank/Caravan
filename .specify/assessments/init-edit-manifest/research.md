# Idea Research: Editing an existing manifest with caravan init

- **Slug**: init-edit-manifest
- **Created**: 2026-12-08
- **Evidence confidence (overall)**: medium — the technical feasibility is measured; the demand
  rests on one statement by the owner and no observed use.

## Users & Demand

- The only recorded request is the owner's, 2026-11-16, made while feature 013 was clarified
  ("create only, editing later"). — [source: `.specify/memory/constitution.md`, sync report
  4.2.0 → 4.3.0; `docs/roadmap.md` line 43] (confidence: high that it was asked; low on how much it
  is needed)
- No issue, pull request comment or run record shows an author trying to change a manifest with
  `init` and failing. Caravan is at `0.1.0rc5` (`pyproject.toml`) and unreleased, so the author
  population is the owner and the shipped examples. — [source: `pyproject.toml`; open PRs #23, #30,
  #32 checked 2026-12-08] (confidence: high)
- Stated want vs. observed behaviour: what is observed is that authors edit manifests by hand —
  every example under `examples/` carries 8–13 comment lines that `init` does not write (header
  prose, per-field reasons). That is the layout the idea wants to keep. — [source: `grep -c '#'
  examples/*.yaml`] (confidence: high)
- The UX research of 2026-11 names the manifest, not `init`, as the main interface ("`init` ist nur
  ein Weg, schneller zum ersten Manifest zu kommen") and does not mention editing as a need. —
  [source: `specs/013-guided-manifest-setup/ux-research-2026-11.md`, §1 and §6] (confidence: high
  that it is not mentioned)

## Prior Art

- **Inside Caravan, today**: `init` refuses an existing target unless `--overwrite` or a trailing
  `!` confirms replacing it; replacing writes a fresh file and drops every comment and hand edit.
  — [source: `src/caravan/init/session.py:686`, `src/caravan/cli/init.py:63`] (confidence: high)
- **Feature 013, FR-026**: "The setup MUST only create new manifests. Opening an existing manifest
  and changing it (adding a column, changing a board) while keeping the author's comments and layout
  is out of scope" — the two examples it names (a column, a board) are the only stated use cases. —
  [source: `specs/013-guided-manifest-setup/spec.md:319`] (confidence: high)
- **Feature 013, R9**: the writer already uses `ruamel.yaml` round-trip types (`CommentedMap`) to
  write comments; it builds them from answers, it does not load a file. — [source:
  `specs/013-guided-manifest-setup/research.md` R9; `src/caravan/manifest/_yaml.py`
  `dump_commented`] (confidence: high)
- **Feature 015 (PR #30, open, not merged)**: `init` becomes "one proposal, then one decision":
  every item shown at once, `a` adjusts one item, the full-screen interface and the `authoring` extra
  are removed, constitution to v4.5.0. Its amendment text keeps "never editing an existing manifest".
  An "adjust one item of a whole-manifest view" loop is exactly the interaction an edit mode would
  reuse. — [source: PR #30 body; `git diff origin/main...claude/caravan-init-proposal-redesign-aolf81
  -- .specify/memory/constitution.md`] (confidence: high that it is proposed; unknown whether and
  when it merges)
- **External**: comment-preserving edit commands exist in other ecosystems and are built on a
  format-preserving document model rather than load-and-dump: `cargo add` and `uv add` (toml_edit),
  `poetry add` (tomlkit). They edit one well-known table (dependencies), not arbitrary fields. —
  [ASSUMPTION: well known, not fetched for this assessment] (confidence: medium)
- **Ludwig**, the closest prior art (UX research §1), has no wizard and no editor; the YAML is
  edited by hand. — [source: `specs/013-guided-manifest-setup/ux-research-2026-11.md` §1]
  (confidence: medium, second-hand)

## Market & Context

- What authors do today instead: open the YAML in an editor. The manifest is designed to be written
  by hand (Principle I), is short (the examples are 60–100 lines), and `caravan validate` names the
  field path, what was wrong and what is accepted (Principle IX). — [source:
  `.specify/memory/constitution.md` Principles I, IX; `examples/*.yaml`] (confidence: high)
- Cost of doing nothing: an author who wants `init`'s help for a change (e.g. the profile of a new
  column, the memory per board) either re-runs `init` and loses their comments with `--overwrite`,
  or runs it to a scratch file and copies the part across by hand. — [ASSUMPTION: derived from the
  code paths above; not observed] (confidence: medium)
- Before 1.0.0 the schema changes without migration (Principle IX), so the manifests an editor would
  open are short-lived; a manifest of an older `caravan/vX.Y` is refused on load. — [source:
  constitution Principle IX; `src/caravan/manifest/version.py` `SCHEMA_VERSION = "caravan/v0.3"`]
  (confidence: high)

## Data & Constraints

- **Constitution, two clauses stand in the way**:
  - Principle IX, first bullet: "the framework MUST NOT rewrite the user's file." — [source:
    constitution, Principle IX] (confidence: high)
  - Principle XII, `init` bounds: "it writes one new manifest and nothing else … it never edits an
    existing manifest. Editing one while keeping the author's comments and layout is a different
    capability and would need its own amendment." The 4.3.0 rationale says why: editing "sits next
    to what Principle IX forbids when the framework loads a manifest". — [source: constitution
    Principle XII and sync report 4.3.0] (confidence: high)
  - Both are owner decisions; an amendment needs a written rationale and a version bump
    (Governance). — [source: constitution, Governance] (confidence: high)
- **Dependency budget (Principle XII)**: no new dependency is needed. `ruamel.yaml>=0.18` is already
  one of the two direct runtime dependencies, installed at 0.19.1, and its round-trip mode is the
  format-preserving model. `_yaml.py` is already the one module allowed to import it. — [source:
  `pyproject.toml`; `uv run python -c 'import ruamel.yaml'` → 0.19.1] (confidence: high)
- **Round-trip fidelity, measured 2026-12-08** with `ruamel.yaml` 0.19.1, `YAML()` round-trip,
  `preserve_quotes=True`, on the four manifests in `examples/` and on a constructed probe
  (scripts in the session scratchpad, not committed):
  - Load and dump unchanged: **byte-identical on all four examples**, but only with the indent the
    files use (`mapping=2, sequence=4, offset=2`); with ruamel's default indent 14–26 lines change
    per file. The indent has to be detected per file. — (confidence: high, measured)
  - Change one scalar and append one list item: exactly the 2 edited lines differ (4 diff lines) in
    each example; comments, flow style and blank lines elsewhere are untouched. — (confidence:
    high, measured)
  - Kept: blank lines between sections, anchors and aliases, single and double quotes, long flow
    lists, comment-only lines inside a mapping. — (confidence: high, measured)
  - **Not kept**: mixed indentation is normalised (the deviating block is re-indented); CRLF line
    endings become LF (every line changes); a `---` document start marker is dropped; trailing
    whitespace is stripped. — (confidence: high, measured)
  - **Comment ownership**: a full-line comment above a key is stored on the *previous* key.
    Deleting the previous key deletes the comment that described the next one; deleting the
    described key leaves its comment orphaned above whatever follows. A new key is written in block
    style unless the writer marks it as flow. — (confidence: high, measured)
- **Coverage of `init`**: it asks 12 questions mapping to `dataset`, `export.targets`,
  `export.quantization`, the first output feature (name, type, `normal_label`, budget),
  `input_features`, `preprocessing.window_size`, `model.template`, `model.params`, `model.name`.
  The examples also carry `trainer`, `random_seed`, `preprocessing.split`, `export.formats`,
  `export.representative_samples`, `export.test_windows`, `model.version`, and two of them use
  image/frame inputs that `init` declines ("init does not set up image …"). An editor built on
  `init`'s questions could not reach those fields. — [source: `src/caravan/init/session.py:61–107,
  574`; `examples/*.yaml`] (confidence: high)
- `init` reads the data to propose; an edit that adds a column needs the data at hand as well. —
  [source: `src/caravan/init/session.py`, `profile.py`] (confidence: high)

## Evidence Against the Idea

- **No observed demand.** One owner statement, no user, no failed attempt on record; the product is
  pre-release. — [source: as above] (confidence: high)
- **A text editor already does it**, with `caravan validate` as the safety net; the manifest is
  built to be hand-written (Principle I) and is short. The marginal value is `init`'s proposals and
  memory figures during a change, not the editing itself. — [source: constitution Principles I, IX]
  (confidence: medium)
- **It cuts against two constitutional clauses**, one of them (IX, "MUST NOT rewrite the user's
  file") a core promise of the manifest contract; the owner excluded it on purpose twice (4.3.0,
  and again in PR #30's 4.5.0 text). — [source: constitution; PR #30] (confidence: high)
- **The ground is moving.** Feature 015 rewrites `init`'s interaction model and removes the
  full-screen mode; an edit mode specified before 015 lands would be specified against an
  interface that is about to disappear. — [source: PR #30] (confidence: high)
- **"Keeping layout" cannot be total** with the library already installed: CRLF, `---`, mixed
  indentation, trailing whitespace and comment ownership on deletion are measured failure cases.
  A promise of "byte-identical except the edited lines" would need either refusals for those files
  or work around the library. — [source: measurement above] (confidence: high)
- **Short-lived files before 1.0.0**: a schema bump makes every existing manifest unloadable, so an
  editor cannot help across versions unless it migrates, which Principle IX defers to 1.0.0. —
  [source: constitution Principle IX] (confidence: high)

## Gaps & Open Questions

- [NEEDS CLARIFICATION: is the need real now, or a later convenience — does the owner edit
  manifests through `init` often enough, or would a scratch-file run plus copy suffice?]
- [NEEDS CLARIFICATION: which fields an edit must reach — only what `init` asks (FR-026's column
  and board), or every field of the schema]
- [NEEDS CLARIFICATION: is "keeping layout" satisfied by "only the edited lines change, refuse the
  file otherwise" (CRLF, `---`, mixed indent), or must every file be accepted]
- [NEEDS CLARIFICATION: the amendment's exact shape — a narrow exception to IX for `init` acting on
  the author's explicit request, or a rewording of IX's "framework MUST NOT rewrite" to "MUST NOT
  rewrite on load"]
- [NEEDS CLARIFICATION: does this wait for feature 015 (PR #30) to merge; the intake's question
  "line-by-line and full-screen, or one" becomes moot if 015 removes full-screen]
- [NEEDS CLARIFICATION: behaviour on a manifest of an older `caravan/vX.Y` — refuse with the change
  note (as `validate` does), which is the only option Principle IX allows before 1.0.0]

## Sources

- `.specify/memory/constitution.md` v4.4.0 (repository, local)
- `docs/roadmap.md` (repository, local)
- `specs/013-guided-manifest-setup/spec.md`, `research.md`, `ux-research-2026-11.md` (repository)
- `src/caravan/init/session.py`, `src/caravan/cli/init.py`, `src/caravan/manifest/_yaml.py`,
  `src/caravan/manifest/version.py`, `pyproject.toml`, `examples/*.yaml` (repository)
- https://github.com/mhabedank/caravan/pull/30 (host: github.com, policy: allowlisted; read via
  `gh api`)
- Round-trip measurements: ad-hoc scripts run 2026-12-08 against `ruamel.yaml` 0.19.1 from the
  project's lock; results recorded above, scripts not committed
