# Decision: Editing an existing manifest with caravan init

- **Slug**: init-edit-manifest
- **Decided**: 2026-12-08 (first pass: needs-clarification; re-decided the same day after the owner's answers)
- **Verdict**: go — the spec starts only after feature 015 (PR #30) is merged
- **Artifacts reviewed**: intake.md | research.md | problem.md | concept.md

## Owner's answers (2026-12-08)

Given in the session "Assess: init-edit-manifest", in reply to the five blocking questions of the
first pass (kept below for the record):

1. Editing is needed in v0.1, as the roadmap row says — "ja".
2. The amendment is approved in the proposed shape: Principle IX keeps "MUST NOT rewrite the
   user's file" for every load and every stage; Principle XII's `init` bullet replaces "never edits
   an existing manifest" with bounds (explicit request, only the asked-for values change, every
   other byte kept or the file refused with a reason, validated before replace, atomic) — "ja".
3. "Refuse what cannot be kept exactly" is the accepted meaning of "keeping comments and layout"
   — "ja".
4. Fields: "kein plan, mach erstmal minimal invasiv und komplex". Read as: start minimally
   invasive — only the fields `init` asks about are editable, every other field is carried through
   untouched — with wider coverage left for later. The specify session confirms this reading with
   the owner in `/speckit-clarify` if in doubt.
5. Wait for feature 015 (PR #30) — "ja".

## Scorecard

| Criterion | Rating | Justification |
|-----------|--------|---------------|
| Problem validity | adequate | The gap is real in the code: `--overwrite` drops every comment (`session.py:686`); FR-026 names concrete changes (a column, a board); the owner confirms the need for v0.1. |
| Evidence strength | adequate | Technical evidence is strong (round-trip measured byte-exact on 4 of 4 examples, failure cases measured). Demand rests on the owner, who is the product's decider and its only author today, and who confirmed it for v0.1. |
| Value vs. inaction | adequate | Small today, but the owner places it in v0.1; the cost of building is bounded by "exact or refuse" and by limiting it to `init`'s fields. |
| Feasibility / appetite | adequate | Option B is medium on top of feature 015, no new dependency, testable promise; rabbit holes named and bounded. Depends on PR #30, made an explicit precondition. |
| Strategic fit | strong | The owner approved the amendment's shape (answer 2); the edit stays inside XII's `init` bounds and leaves IX untouched for loading and stages. |
| Risk posture | adequate | Silent reformatting is excluded by "exact or refuse"; comment ownership on removal has a bounded rule; the sequencing risk is handled by waiting for #30. |

## Verdict & Rationale

**go, with Option B, after PR #30.** The first pass stopped on two things only the owner could
settle: whether the need is present now, and whether the constitution may let `init` write into an
author's file. The owner answered both (v0.1; amendment approved), accepted the exact-or-refuse
meaning of "keeping layout", chose the minimally invasive scope, and asked to wait for feature 015.
With that, evidence strength and strategic fit clear the bar, and the shaped Option B is the
approach. The spec carries the amendment, as feature 013 carried v4.3.0; since PR #30 bumps the
constitution to v4.5.0, this one follows it (MINOR, v4.6.0 if nothing else lands in between).

## First pass (2026-12-08): needs-clarification

The first pass rated evidence strength `weak` (one owner statement, no observed use) and strategic
fit `unknown` (Principles IX and XII forbid editing; the amendment is the owner's), and asked the
five questions answered above.

## If go — Handoff to `/speckit-specify`

- **Precondition**: start only after PR #30 (feature 015, `caravan init` proposes the whole
  manifest at once) is merged. If #30 is closed unmerged, return to this assessment: Option B is
  then re-shaped against feature 013's question-by-question dialogue.
- **Problem**: an author cannot get `init`'s help (data profile, proposals, memory per board) for a
  change to an existing manifest without losing their comments and layout; `--overwrite` replaces
  the whole file.
- **Chosen approach**: Option B of `concept.md` — `init` opens an existing manifest and the data it
  names, shows it as feature 015 shows a proposal, and lets the author adjust the items `init`
  already asks about. Only the lines carrying changed values differ; every other byte is kept. A
  file `init` cannot reproduce exactly (CRLF, `---`, mixed indentation, trailing whitespace —
  measured in `research.md`) is refused with the reason and the hand edit that makes it editable,
  never reformatted. A manifest of another `caravan/vX.Y` is refused as `validate` refuses it.
  The edited bytes pass `validate` before an atomic replace. Usable without a terminal, the
  changes given as options. No new dependency: `ruamel.yaml` round-trip, behind `_yaml.py`.
- **Constitution**: the spec includes the amendment the owner approved on 2026-12-08 — Principle
  XII's `init` bullet loses "it never edits an existing manifest" and gains the bounds above;
  Principle IX's "MUST NOT rewrite the user's file" stays for every load and stage (a sentence may
  name `init`'s explicit edit as outside it). MINOR bump after PR #30's v4.5.0.
- **In scope**: the fields `init` asks about (dataset, boards, quantization, output name, type,
  `normal_label`, budget, inputs, window, template, params, name); exact-or-refuse writing;
  validation before replace; non-terminal use; the roadmap row moves to in progress.
- **Out of scope**: fields `init` does not ask about (carried through unchanged); migration of
  older schema versions; image and frame inputs; reformatting; a full-screen interface; any change
  to how stages load a manifest.
- **Success metrics**: on every manifest in `examples/`, an edit changes only the lines with
  edited values; the result passes `validate` before success; no dependency or extra added; every
  file that cannot be reproduced exactly is refused, never reformatted.
- **Carried-forward open questions**: the reading of the owner's answer 4 ("minimal invasiv und
  komplex"); the comment-ownership rule when a column or board is removed; the style and position
  of an inserted item; how rippled proposals (window, params, budget) after a new column are
  offered; a wider corpus than four files for the exact-reproduction check.
