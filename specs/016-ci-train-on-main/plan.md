# Implementation Plan: Training Runs on Main, Not on Every Pull Request

**Branch**: `claude/016-ci-train-on-main` | **Date**: 2026-12-08 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/016-ci-train-on-main/spec.md`

## Summary

The `train` job of `ci.yml` gets a condition that skips it on pull requests; the workflow gains a
`v*` tag trigger and a manual start, so `train` runs on `main`, on release tags and on request. The
two checks inside `train` that need no training framework (the verify extra stays out on 3.15 and
`quantize` exits 4; the verify extra's weight) move to a new fast job `extras-window` that runs on
pull requests. A unit test holds the wiring. The constitution is amended (next MINOR after `main`, fixed at the rebase before merge) so the
merge gate for a stage takes the pilot's end-to-end run from the recorded local validation before
the merge and from CI after it — the amendment goes to the owner for approval before it is written.

## Technical Context

**Language/Version**: GitHub Actions YAML; Python 3.13–3.15 for the test.

**Primary Dependencies**: none new. The test uses `ruamel.yaml` and `pytest`, already present.

**Storage**: N/A

**Testing**: pytest, `tests/unit/test_workflow_triggers.py` (new) beside
`tests/unit/test_workflow_shell.py`.

**Target Platform**: GitHub-hosted `ubuntu-latest` runners.

**Project Type**: CLI library — this feature touches only its CI plumbing and governance.

**Performance Goals**: a pull request's `ci.yml` run under 2 minutes wall time (SC-001); minutes
down by at least 80 % (SC-002).

**Constraints**: the five fast jobs unchanged (FR-003); amendment approved by the owner before it is
written (FR-005); one pull request (FR-009).

**Scale/Scope**: one workflow file, one new test, one constitution amendment, one row in
`docs/ref/budgets.md`.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Rule | Status before design | After design |
|---|---|---|
| Development Workflow — gate before merging a change to a stage ("pilot … in continuous integration") | **Conflict** with FR-001 under the current text | Resolved by the amendment (next MINOR) ([contracts/amendment.md](contracts/amendment.md)), which the owner commissioned; written only after their approval |
| Development Workflow — gate before merging any change (layering, install budget) | `test` and `install-budget` stay on PRs | Pass |
| Development Workflow — gate before opening a PR (local validation) | Applies: this feature touches code | Pass, with the training suite recorded (R7) |
| Development Workflow — gate before a release (pilot runs green) | `release.yml` unchanged; `ci.yml` adds the tag | Pass |
| Resources & Cost Discipline — CI minutes spent where they verify code | This feature serves it | Pass |
| Resources & Cost Discipline — docs rules, batching | Unchanged | Pass |
| Principle IV — labelled numbers | Durations and counts `measured`; the job estimate `estimated` | Pass |
| Principle V — budgets | No budget changed; the install-budget job untouched | Pass |
| Principle XII — dependencies, extras, verbs, Python policy | Nothing added. The 3.15 check keeps running on PRs (FR-004) | Pass |
| Principle XI | No session selects or evaluates a model | Pass |
| Principle IX — manifest contract | Untouched | Pass |

No deviation remains after the amendment. Complexity Tracking is empty.

## Project Structure

### Documentation (this feature)

```text
specs/016-ci-train-on-main/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── ci-triggers.md
│   └── amendment.md
├── checklists/requirements.md
└── tasks.md
```

### Source Code (repository root)

```text
.github/workflows/ci.yml                 # triggers, `if` on train, new job extras-window, comments
tests/unit/test_workflow_triggers.py     # new: holds contracts/ci-triggers.md
docs/ref/budgets.md                      # one row: which job prints the verify-alone weight
.specify/memory/constitution.md          # the amendment (next MINOR), after the owner's approval
```

**Structure Decision**: no source under `src/` changes.

## Phases

- **Phase 0** — [research.md](research.md): R1 trigger semantics (documented), R2 job condition,
  R3 what leaves `train`, R4 bump and wording, R5 the test, R6 places stating the old rule, R7 local
  validation.
- **Phase 1** — [data-model.md](data-model.md) (the local-validation record),
  [contracts/](contracts/) (trigger matrix; amendment text), [quickstart.md](quickstart.md).

## Order of work

1. Owner approves the amendment text (blocking for step 4 only).
2. Test first: `test_workflow_triggers.py`, red against today's `ci.yml`.
3. `ci.yml`: triggers, condition, `extras-window`, comments; test green, `test_workflow_shell.py`
   still green.
4. Constitution amendment as approved; `budgets.md` row.
5. Local validation including the training suite; record; one PR with the record in its body.

## Complexity Tracking

None.
