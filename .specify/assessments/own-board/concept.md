# Concept: A board of one's own, described next to the manifest

- **Slug**: own-board
- **Created**: 2026-12-08
- **Recommended option**: B — the manifest names its board files

## Options

### Option A — A `boards/` directory found by convention

- **Sketch**: if a directory `boards/` exists next to the manifest, every `*.yaml` in it is loaded
  as a board description, beside the shipped ones. `export.targets` names a project board by its
  identifier, as it names a shipped one. The manifest does not change.
- **Appetite**: medium (about two weeks)
- **Trade-offs**: no schema version and nothing for the author to declare, and it is the pattern
  PlatformIO uses. On the other hand the manifest is no longer the whole input (Principle I): a
  file the manifest never mentions changes the run, and a reader of the manifest cannot see it.
  The cache key and report must still pick the files up, with less to anchor them. A stray file in
  `boards/` is loaded and validated even when no target names it, and can break a run that never
  uses it.
- **Rabbit holes**: what "next to the manifest" means for `caravan boards` run without a manifest;
  a project that keeps several manifests in one directory and wants different boards.

### Option B — The manifest names its board files

- **Sketch**: a new manifest field (name for the spec; e.g. a list of paths under `export`) names
  one or more board description files, relative to the manifest, like `dataset.path`. Each file is
  validated exactly as a shipped board is (S-1, E-1, identifier = file name), and its identifier
  becomes a valid entry of `export.targets`. Every verb that reads boards uses the combined set:
  `validate`, `build` (fit check), `export`, and `init` when it offers boards. The board file's
  content goes into the cache key of every stage that reads `export.targets`. The run report and
  the export documentation say where each board came from (shipped, or the project path with its
  fingerprint). A project board whose identifier collides with a shipped one is refused, naming
  both. The schema becomes `caravan/v0.4` with a change note. The edit by hand is "none, unless
  you add a board".
- **Appetite**: medium (about two weeks)
- **Trade-offs**: explicit and readable: the manifest stays sufficient (Principle I), the field is
  read by stages (Principle I's "every field is read"), and reproducibility has a declared input
  to hash (Principle III). It costs a schema version and a change note, which Principle IX allows
  before 1.0.0. Authors write one line more than in Option A.
- **Rabbit holes**: threading one registry through every reader. Today `fit` and `export` call
  `default_registry()` directly, and `export` has an untested path that assumes B-1 already refused
  unknown boards. Getting board content, not just identifiers, into the stage projection so the
  cache key sees it. Kernel coverage (`accel`) must stay limited to shipped kernel libraries. The
  boundary with `board-memory-figures`: if both change the board schema, they must not conflict.

### Option C — Do nothing in code; make contributing a board easy

- **Sketch**: keep the board set closed to releases. Rewrite the how-to as "contribute your board":
  a template file, a checklist for sources, the reference pages to update. `init`'s question
  points there.
- **Appetite**: small (days)
- **Trade-offs**: no code and no schema change, and every board that arrives is reviewed and
  listed for everyone. But an author still cannot target their part from a released install until
  a pull request is merged *and* released. The quiet fallback (naming the nearest board) stays.
  Principle VII's "growth costs a data file rather than a pull request to the core" is not met.
- **Rabbit holes**: none technical. The risk is that the roadmap item stays open in substance.

## Recommendation

**Option B.** It meets every goal in `problem.md`: a released install can target the author's
part, the board passes the same gates, the run stays reproducible because the board is a declared
input, and provenance is reportable because the manifest says where the file is. It costs about
the same as Option A. A's saving (no schema version) is small before 1.0.0, and its price, an
input the manifest does not show, goes against Principle I and makes Principle III harder.
Option C is cheaper but leaves the problem as it is.

Most of the work is not loading the file, since `load_directory` and the validation context
already exist. It is making one board set reach every verb and the cache key. The spec should
treat that as the core of the feature, not a detail.

## Out of Scope (for the recommended option)

- Memory figures in the board schema (usable RAM, largest block, arena estimate):
  `board-memory-figures`.
- `init` writing a board file. It may *offer* project boards already named in a manifest it does
  not write; writing one waits for amendment (b) of Principle XII.
- Project-supplied kernel library descriptions; `accel` stays `cmsis-nn | esp-nn | none`.
- Shadowing shipped boards.
- `caravan boards` searching directories without a manifest. It may take a manifest argument to
  show the combined set; the spec decides.
- A board catalogue, download or shared registry.
- New shipped boards.

## Assumptions to Validate

- A schema bump to `caravan/v0.4` is acceptable now, and other v0.1 items planning schema changes
  (e.g. `board-memory-figures`, `init-edit-manifest`) can share or sequence it. [owner / Features]
- Refusing identifier collisions is enough. No author needs to override a shipped board's
  values; if one does, that is a defect in the shipped board, reported as a bug.
- Putting the board file's content into the cache key of `build`/fit and `export` does not
  invalidate caches for manifests that name no project board.
- `export.targets` remains a list of identifiers. Project boards join by identifier, not by path.
- At least one real author or zoo model will name a board Caravan does not ship within v0.1/v0.2
  (Principle X). Otherwise the feature is built ahead of its driver.
