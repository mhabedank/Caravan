# Decision: Editing an existing manifest with caravan init

- **Slug**: init-edit-manifest
- **Decided**: 2026-12-08
- **Verdict**: needs-clarification
- **Artifacts reviewed**: intake.md | research.md | problem.md | concept.md

## Scorecard

| Criterion | Rating | Justification |
|-----------|--------|---------------|
| Problem validity | adequate | The gap is real in the code: `--overwrite` drops every comment (`session.py:686`), and FR-026 names concrete changes (a column, a board). But a text editor plus `validate` already covers it. |
| Evidence strength | weak | Technical evidence is strong (round-trip measured byte-exact on 4 of 4 examples, failure cases measured). Demand evidence is one owner statement, no observed use, pre-release product. The gate rule takes the weaker side. |
| Value vs. inaction | weak | Cost of inaction is small and bounded today (one author, manifests short-lived before 1.0.0, workaround via a scratch file). Value grows after 1.0.0. |
| Feasibility / appetite | adequate | Option B is medium on top of feature 015, needs no new dependency; its promise is testable. Rabbit holes (comment ownership on removal, ripple of a new column) are named and bounded. Depends on an unmerged PR. |
| Strategic fit | unknown | Conflicts with Principle IX ("MUST NOT rewrite the user's file") and XII (`init` "never edits an existing manifest"); the owner excluded editing on purpose in 4.3.0 and again in PR #30's 4.5.0 text, but also placed it on the roadmap for v0.1. Only the owner's amendment decision settles it. |
| Risk posture | adequate | The main risk — silent reformatting of the author's file — is mitigated by "exact or refuse"; the comment-ownership risk is identified with a bounded rule. The sequencing risk (015 not merging) is unmitigated but visible. |

## Verdict & Rationale

**needs-clarification.** The idea is promising and technically sound: the installed `ruamel.yaml`
keeps the shipped manifests byte for byte, and Option B gives a testable promise without a new
dependency. But a `go` requires evidence strength `adequate` or better, and the demand side is a
single owner statement with no observed use (`weak`). More decisively, strategic fit is `unknown`
by construction: the work cannot be specified until the owner decides whether, and in what words,
the constitution lets `init` write into an author's file — the very thing Principles IX and XII
forbid today, and that the open feature 015 reaffirms. Per `CLAUDE.md`, an amendment goes to the
owner first. And the interface Option B builds on is feature 015's, which is still an open pull
request. Handing `/speckit-specify` this idea now would ask it to spec against a constitution and an
interface that are both undecided.

## If needs-clarification

- **Blocking questions** (all for the owner):
  - [NEEDS CLARIFICATION: Is editing needed in v0.1, as the roadmap row says, or after 1.0.0, when
    manifests outlive releases? If after 1.0.0, Option A applies and the roadmap row moves.]
  - [NEEDS CLARIFICATION: Amendment — may `init`, on the author's explicit request, write a changed
    version of an existing manifest, with only the lines carrying changed values differing? Proposed
    wording: Principle IX's "the framework MUST NOT rewrite the user's file" is kept for every load
    and every stage; Principle XII's `init` bullet replaces "it never edits an existing manifest"
    with bounds: explicit request, only the asked-for values change, every other byte kept or the
    file refused with a reason, validated before replace, same atomic write.]
  - [NEEDS CLARIFICATION: Is "refuse what cannot be kept exactly" (CRLF, `---`, mixed indentation,
    trailing whitespace) acceptable as the meaning of "keeping comments and layout"?]
  - [NEEDS CLARIFICATION: Only the fields `init` asks about (inputs, boards, output, window,
    template, params, budget, name, quantization, dataset), or every field?]
  - [NEEDS CLARIFICATION: Does this wait for feature 015 (PR #30) to merge? Recommended: yes.]
- **Revisit stage**: decide — once the owner has answered and, if the answer is "v0.1, with the
  amendment", once PR #30 is merged. `research.md`, `problem.md` and `concept.md` stand; only the
  scorecard's evidence and strategic-fit rows change. The verdict then becomes `go` with Option B,
  or `kill` (Option A: roadmap row moved past 1.0.0 with date and reason).

## If go — Handoff to `/speckit-specify`

Not applicable yet. Prepared for the re-decision, to be confirmed then:

- **Problem**: an author cannot get `init`'s help for a change to an existing manifest without
  losing their comments and layout.
- **Chosen approach**: Option B — `init` opens an existing manifest and its data, shows it as
  feature 015 shows a proposal, lets the author adjust the items `init` asks about, and writes only
  the changed lines; files it cannot reproduce exactly, and other schema versions, are refused with
  a reason.
- **In scope / out of scope**: in — `init`'s fields, exact-or-refuse writing, validation before
  replace, non-terminal use. Out — migration, other fields, images, reformatting, full-screen,
  changes to loading.
- **Success metrics**: only edited lines differ on every example; `validate` passes before success;
  no dependency or extra added; un-reproducible files refused, never reformatted.
- **Carried-forward open questions**: comment-ownership rule on removal; style of inserted items;
  how rippled proposals (window, params, budget) are offered; a wider corpus for the exact-
  reproduction check.
