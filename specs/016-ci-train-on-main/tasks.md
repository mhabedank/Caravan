# Tasks: Training Runs on Main, Not on Every Pull Request

**Input**: Design documents from `specs/016-ci-train-on-main/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/, quickstart.md

**Tests**: one plumbing test is part of the design (research R5); it is written first.

## Phase 1: Setup

- [X] T001 Present the amendment text in `specs/016-ci-train-on-main/contracts/amendment.md`
      to the owner and record the answer (approved / changed) in this file under "Owner decisions".
      Blocks T010 only.

## Phase 2: Foundational

- [X] T002 Write `tests/unit/test_workflow_triggers.py` holding points 1–6 of
      `specs/016-ci-train-on-main/contracts/ci-triggers.md`; run it against today's
      `.github/workflows/ci.yml` and see it fail.

## Phase 3: User Story 1 — a pull request is checked in under a minute (P1)

**Independent test**: `contracts/ci-triggers.md` row "pull_request, code touched".

- [X] T003 [US1] In `.github/workflows/ci.yml`, give `train` the condition
      `if: github.event_name != 'pull_request'` (research R2).
- [X] T004 [US1] In `.github/workflows/ci.yml`, add job `extras-window` (Python 3.14 and 3.15 via
      uv, no `train` extra) and move into it, verbatim, the verify-alone weight from "record what
      each extra weighs" and the step "the verify extra does not resolve on 3.15 …"; `train` keeps
      the `train+verify` weight (research R3, FR-004).

## Phase 4: User Story 2 — training still runs where the merge lands (P1)

**Independent test**: `contracts/ci-triggers.md` rows push/tag/dispatch.

- [X] T005 [US2] In `.github/workflows/ci.yml`, add `tags: ["v*"]` under `on.push` and an empty
      `workflow_dispatch:`; `paths` lists unchanged (research R1, FR-002, FR-003).
- [X] T006 [US2] Rewrite the header comment of `.github/workflows/ci.yml` and the comment of the
      `train` job: when `train` runs, why, and that the pre-merge training is recorded in the PR's
      local validation (FR-008).
- [X] T007 [US2] Run `tests/unit/test_workflow_triggers.py` and `tests/unit/test_workflow_shell.py`:
      both green.

## Phase 5: User Story 3 — the training is run before the merge and recorded (P2)

- [X] T008 [US3] Run the local validation of `specs/016-ci-train-on-main/quickstart.md` §2 on the
      head commit, including the whole suite with `train,verify` on 3.13; record each environment
      as in `data-model.md` (Local-validation record: commit, environment, command, result,
      duration, machine) under "Local validation" below, labelled `measured`.
- [X] T009 [US3] Put the same record in the pull request description under `## Local validation`.

## Phase 6: User Story 4 — the constitution says what is done (P2)

- [X] T010 [US4] After T001's approval, write the approved text into
      `.specify/memory/constitution.md`: the merge gate in Development Workflow & Quality Gates,
      the local-validation bullet and the new training-job bullet in Resources & Cost Discipline,
      the Sync Impact Report prepended (the current report becomes "Previous report"), version =
      next MINOR after `main` as checked right before the commit, Last Amended = that date (FR-005, FR-006).
- [X] T011 [P] [US4] In `docs/ref/budgets.md`, the verify-alone weight row names the
      `extras-window` job instead of "the same job" (research R6, FR-010).

## Phase 7: Polish

- [X] T012 Re-run the plan's constitution check against the result; read the amended constitution
      beside `ci.yml` (SC-005).
- [X] T013 Commit, push, open one draft PR with the local-validation record; after its CI run,
      record the measured wall time and minutes of `ci.yml` on the PR (SC-001, SC-002).
- [ ] T014 After the merge (not part of the PR): note the first `main` run with `train` (SC-003).

## Dependencies

T001 → T010. T002 → T003–T005 → T007. T003–T007, T010, T011 → T008 → T009/T013.
T011 is independent of the workflow tasks.

## Parallel opportunities

T011 with T003–T006; T001 (waiting on the owner) with everything except T010.

## Implementation strategy

US1 and US2 are one edit of one file and land together; US3 and US4 are what make that edit
compliant. All of it is one pull request (FR-009).

## Owner decisions

- 2026-12-08: option 2 of 3 (train off pull requests), MINOR amendment, one PR (via the Release
  session).
- 2026-12-08, clarify: the framework-free checks go to their own fast job; the record lives in the
  PR description.
- 2026-12-09, T001: amendment text approved as proposed. Written as 4.5.0 → 4.6.0, since PR #30
  (feature 015) had taken `main` to 4.5.0 in the meantime (Features' notice of 2026-12-08).
- Rebase onto `main` 2026-12-09: feature 015 had removed the `authoring` job; the workflow change
  was re-applied on top, and the spec documents count five fast jobs instead of six.

## Local validation

Commit `2c2dbd7` (the code head; later commits on this branch touch only `specs/016-ci-train-on-main/`).
Machine: this session's cloud container. All numbers `measured`, 2026-12-09.

| Environment | Command | Result | Duration |
|---|---|---|---|
| lint, format | `uv run ruff check src tests docs/_ext`; `uv run ruff format --check src tests docs/_ext` | all checks passed; 277 files formatted | — |
| `test` 3.13 | `uv run --python 3.13 pytest tests/unit tests/contract tests/integration tests/layering -q` | 1015 passed, 0 failed, 10 skipped | 25.2 s |
| `test` 3.14 | same, `--python 3.14` | 1015 passed, 0 failed, 10 skipped | 18.5 s |
| `test` 3.15 | same, `--python 3.15` | 1015 passed, 0 failed, 10 skipped | 17.6 s |
| `measure` 3.13 | `uv run --python 3.13 --extra verify pytest tests/verify tests/unit tests/contract -q` | 943 passed, 0 failed, 4 skipped | 13.7 s |
| `measure` 3.14 | same, `--python 3.14` | 943 passed, 0 failed, 4 skipped | 12.2 s |
| `extras-window` | the job's two shell steps, run by hand | verify alone on 3.14: 115 MiB, 14 packages; no runtime on 3.15; `quantize` exit 4 | 3 s |
| `train` 3.13, `train,verify` | `python -m pytest tests -q` in a venv with `-e ".[train,verify]" pytest packaging` | **1298 passed, 0 failed, 15 skipped** | 1252.8 s (20:52) |

Not run locally: `clean-environment` and `install-budget` (unchanged jobs; they run on this PR).


## CI on the pull request (T013, `measured`, 2026-12-09)

Run of `ci.yml` on head `1b40e8e`, against the last full run on `main` (push, 2026-12-08, with `train`):

| | this PR | last `main` run |
|---|---|---|
| wall time, first job start to last job end | **27 s** | 801 s |
| job time summed (ci.yml jobs) | **148 s** | 960 s |
| per-job minutes rounded up, as GitHub bills them | 10 | 22 |
| `train` | skipped | 801 s |
| `extras-window` | 8 s, success | — (inside `train`) |

SC-001 (under 2 minutes wall time): met. SC-002 (minutes down by at least 80 %): met for job time
(−85 %). Counted in per-job rounded minutes the cut is −55 %, because every short job bills a full
minute. The repository is public, so standard runners cost no paid minutes either way.
