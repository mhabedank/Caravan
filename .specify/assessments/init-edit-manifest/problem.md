# Problem Definition: Changing a manifest with init's help without losing the author's text

- **Slug**: init-edit-manifest
- **Created**: 2026-12-08
- **Inputs used**: intake.md, research.md

## Problem Statement

An author who already has a manifest, with their own comments and layout, and wants to change part
of it (add a column, change a board — FR-026's two examples) cannot get `init`'s help for that
change: `init` only writes new files, and replacing the old one with `--overwrite` throws away every
comment and hand edit. So the help `init` gives — the data profile, the proposals, the memory per
board — is available for the first manifest only, and every later change is made by hand without
it.

## Affected Users & Stakeholders

- **Users**: the manifest author — today the owner, as Caravan is pre-release (research: Users &
  Demand). Affected when a model's inputs or boards change after the first manifest was written and
  commented.
- **Users (prospective)**: agents driving `init` non-interactively (UX research §5–6) — [NEEDS
  CLARIFICATION: whether an agent editing a manifest needs `init` at all, or edits the YAML directly
  and runs `validate`]
- **Stakeholders**: the owner — decides the constitutional amendment (Principles IX and XII) and
  the order relative to feature 015 (PR #30).
- **Stakeholders**: the session "Features" — receives a go as a spec; it also owns feature 015,
  which reshapes `init`.

## Goals

- A change to an existing manifest can be made with the same help `init` gives for a new one
  (proposals from the data, memory per board, the same validation before success).
- What the author wrote and did not ask to change stays as they wrote it: comments, key order,
  blank lines, quoting, flow or block style.
- The result is an ordinary manifest that passes `validate`, as for a new one (XII's `init` bounds).
- Nothing about the author's file changes unless the author explicitly asked for that change (the
  intent of Principle IX's "MUST NOT rewrite the user's file").

## Non-Goals

- Migrating a manifest from an older `caravan/vX.Y` (Principle IX defers migration to 1.0.0).
- Reformatting, normalising or "tidying" a manifest.
- A general YAML editor or a second way to describe a model (XII: `init` is an authoring aid, not
  a stage).
- Changing what `caravan validate`, `render` or any stage does with the file on load.
- Image or frame inputs, which `init` does not set up today.
- Re-deciding the interaction model of `init` — that is feature 015's matter.

## Success Metrics

- On every manifest in `examples/`, an edit through `init` changes only the lines that carry the
  edited values; everything else is byte-identical. (baseline: not possible today; measured
  feasibility with the installed library: 4 of 4 examples, research)
- The edited file passes `validate` before `init` reports success. (baseline: holds for new files,
  feature 013 FR-003)
- An edit never adds a dependency or an extra. (baseline: 2 of 6 direct dependencies, 3 of 4
  extras; research)
- A file that `init` cannot edit without changing lines it was not asked to change (CRLF, `---`,
  mixed indentation, measured in research) is refused with a reason, not silently reformatted.
  (baseline: n/a)
- Qualitative: the owner can make the FR-026 changes (a column, a board) without opening an editor.
  [NEEDS CLARIFICATION: whether the owner wants this measured, e.g. on one real change]

## Cost of Inaction

Authors keep editing manifests by hand, which the manifest is designed for (Principle I) and which
`validate` already guards with actionable errors. What is lost is `init`'s data profile and memory
figures during later changes; the workaround is to run `init` to a scratch file and copy the
relevant part across. With one author and a pre-1.0.0 schema that breaks manifests across
versions, the cost today is small and bounded. It grows with the number of authors, and once the
schema is stable from 1.0.0, when manifests live longer.

## Open Questions

- [NEEDS CLARIFICATION: is the need present now, or a convenience for after 1.0.0 (research: no
  observed demand beyond the owner's statement)]
- [NEEDS CLARIFICATION: which fields an edit must reach — only what `init` asks, or every field]
- [NEEDS CLARIFICATION: is "refuse what cannot be kept exactly" an acceptable meaning of "keeping
  layout"]
- [NEEDS CLARIFICATION: amendment shape — narrow exception for `init` on explicit request, or a
  rewording of Principle IX's "framework MUST NOT rewrite the user's file"]
- [NEEDS CLARIFICATION: does this wait for feature 015 (PR #30); it settles the intake's
  "line-by-line and full-screen, or one" question]
- [NEEDS CLARIFICATION: older `caravan/vX.Y` — refuse with the change note, as `validate` does
  (the only behaviour Principle IX permits before 1.0.0)]
