# Decision: A board of one's own, described next to the manifest

- **Slug**: own-board
- **Decided**: 2026-12-08
- **Verdict**: go
- **Artifacts reviewed**: intake.md, research.md, problem.md, concept.md

## Scorecard

| Criterion | Rating | Justification |
|-----------|--------|---------------|
| Problem validity | strong | Rule B-1 refuses every board outside the three shipped ones. The only way in is to change the installed package (how-to, review §3.7), and naming the nearest board gives a quiet wrong fit verdict. |
| Evidence strength | adequate | The constraints are cited from code and constitution (high). Demand rests on one joint review with three reviewers and no recorded request for a specific board (medium). |
| Value vs. inaction | adequate | Inaction keeps Principle II's scope out of reach for most parts and leaves `init`'s board question pointing at a how-to. Nothing breaks, so the value is reach, not repair. |
| Feasibility / appetite | strong | Option B fits a medium appetite. `load_directory` and the validation context already exist. The work is threading one board set through the stages and the cache key. |
| Strategic fit | strong | Principle VII asks for exactly this ("growth costs a data file", "a third-party board passes the same validation and gates"). It is a v0.1 roadmap item. |
| Risk posture | adequate | The serious risk, a stale cache reuse when a project board changes (Principle III), is identified and made part of the scope. Remaining risks: schema churn shared with sister items, and building ahead of a named driver (Principle X). |

## Verdict & Rationale

**Go, with Option B.** The problem is real and verifiable in code. The constitution already
expects third-party boards. The recommended concept is explicit, keeps the manifest sufficient
(Principle I) and gives reproducibility a declared input to hash (Principle III). The evidence for
demand is the weakest point. It is adequate rather than strong, because it comes from a review, not
from users, and the spec should name a driver board if one exists (Principle X). This does not block
specification: the roadmap already plans the item for v0.1 and the joint review agreed on it.

## If go — Handoff to `/speckit-specify`

- **Problem**: An author whose microcontroller is not one of the boards Caravan ships cannot
  target it from a released install. Adding a board means changing the installed package, and the
  fallback of naming the nearest board gives a wrong fit verdict without warning.
- **Chosen approach**: Option B. A new manifest field names one or more board description files,
  relative to the manifest. Each passes the same validation as a shipped board (S-1, E-1,
  identifier = file name). Its identifier becomes valid in `export.targets`. One combined board set
  reaches `validate`, `build` (fit check), `export` and `init` (offering). The board content enters
  the cache key of every stage that reads boards. Reports and export documentation state each
  board's source, shipped or project path with its fingerprint. A collision with a shipped
  identifier is refused. Schema `caravan/v0.4` with a change note.
- **In scope**: the manifest field and schema version; the combined registry in every board reader
  (today `fit.py:117` and `export.py:269` call `default_registry()` directly); the cache key;
  provenance in run report and export docs; the collision rule; `caravan boards` showing a
  manifest's combined set (form left to the spec); rewriting `docs/howto/add-a-board.md` for the
  project path, with the contribute path kept as a note; reference entries for the new field.
- **Out of scope**: memory figures in the board schema (`board-memory-figures`); `init` writing a
  board file (Principle XII amendment (b), owner decision); project kernel libraries; shadowing
  shipped boards; directory search without a manifest; new shipped boards; a board catalogue.
- **Success metrics**: from a released wheel, a manifest with a project board validates, is
  listed, and runs through `build` and `export` with that board's figures. Editing the board file
  forces recomputation of fit and export. A broken project board fails with the same rule IDs as a
  shipped one. Reports name each board's source and fingerprint. No framework code change per new
  board and no new dependency.
- **Carried-forward open questions**:
  - The field's name and place (under `export` beside `targets`, or top level).
  - Whether the schema bump is shared or sequenced with `board-memory-figures` and
    `init-edit-manifest`. Both sisters may change schemas too, and Features should order them.
  - A named driver board or model (Principle X), if one exists.
  - What `caravan boards` shows with and without a manifest argument.
  - Whether `init` offers project boards from an existing board file now and writes them later,
    after amendment (b).
  - Coordination with `board-memory-figures` on `targets/schema.py`. That assessment (verdict go,
    option A, PR #34) adds usable RAM, the largest contiguous RAM region and application flash,
    each with its own source. Whether they are required or optional is its open question Q5
    (`.specify/assessments/board-memory-figures/decision.md`). This assessment fixes nothing
    there: a board of one's own follows the shared schema, so Q5's answer applies to project
    board files as it does to shipped ones. If the fields become required, every project board
    must carry them, and the rewritten how-to must say where to find them.
