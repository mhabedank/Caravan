# Feature Specification: Training Runs on Main, Not on Every Pull Request

**Feature Branch**: `claude/016-ci-train-on-main` (spec directory `016-ci-train-on-main`)

**Created**: 2026-12-08

**Status**: Draft

**Input**: Assignment from the Release session, approved by the owner on 2026-12-08 (option 2 of 3):
"The CI job `train` in `.github/workflows/ci.yml` takes 10–15 min, every other job under 30 s. It
shall run only on a push to main, on release tags and by workflow_dispatch. Before a merge the
training runs locally and is recorded in the local validation. Together with a constitution
amendment (MINOR) for the gate 'the pilot manifest runs end to end through every implemented stage
in continuous integration' (Development Workflow & Quality Gates). Amendment and workflow change go
into one pull request. Until now even a change to `.gitignore` alone started the whole run. The
owner accepts that a training failure becomes visible only on main."

## Context

`ci.yml` runs six jobs on every pull request that touches anything but documentation. Five of
them finish in well under a minute. The sixth, `train`, installs the training framework and runs
the whole suite with both extras, the pilot manifest end to end through every stage among it; it
takes 10–15 minutes and so sets the wall time and most of the minutes of every run. The file filter
excludes documentation only, so a one-line change to `.gitignore`, a workflow comment or
`pyproject.toml` metadata pays the full training run.

The constitution requires this today. Its gate *before merging a change to a stage* reads: "unit
tests for the changed behaviour pass, and the pilot manifest runs end to end through every
implemented stage in continuous integration". Moving the job off pull requests without changing
that sentence would break it, so the amendment and the workflow change are one change.

The owner chose this option on 2026-12-08 knowing its cost: a pull request whose training breaks
is merged green, and the failure shows on `main` afterwards. What keeps that rare is that the
training is run locally before the merge and its result is written down where a reviewer sees it.

## Clarifications

### Session 2026-12-08

- Q: Should the fast checks inside today's `train` job that need no training framework (the verify
  extra stays out on Python 3.15, `caravan quantize` then exits 4) keep running on every pull
  request? → A: Yes, in a separate fast job without the training framework; only the training
  itself moves to `main`.
- Q: Where is the local validation, including the training suite, recorded? → A: In the pull
  request description, as a "Local validation" block for the head commit; the feature's tasks file
  holds the same record.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A pull request is checked in under a minute (Priority: P1)

The owner (or a session working for them) opens or updates a pull request that touches code. The
fast checks — lint, format, the default suite on every supported Python, the verify suite, the
window of the extras, the clean environment, the install budget — run and report. The training job does
not start.

**Why this priority**: this is the cost the owner wants removed; every other story serves it.

**Independent Test**: open a pull request with a code change and observe the checks it starts.

**Acceptance Scenarios**:

1. **Given** a pull request that changes a file under `src/`, **When** its checks run, **Then**
   every job of `ci.yml` except `train` runs, and `train` is neither run nor reported as pending.
2. **Given** a pull request that changes only `.gitignore`, **When** its checks run, **Then** no
   training happens, and the run takes about as long as its slowest fast job.
3. **Given** a pull request that changes only documentation, **When** it is pushed, **Then**
   `ci.yml` starts nothing, as before.

---

### User Story 2 - Training still runs where the merge lands (Priority: P1)

After a merge, and before a release, the full training job runs as it does today.

**Why this priority**: without it the pilot would no longer run end to end anywhere automatic, and
the amendment would be a loosening rather than a move.

**Independent Test**: push to `main` (by merging), push a release tag, or start the workflow by
hand, and observe that `train` runs.

**Acceptance Scenarios**:

1. **Given** a merge to `main` that touches code, **When** the workflow runs, **Then** `train`
   runs alongside the other jobs.
2. **Given** a pushed tag `v*`, **When** the workflow runs, **Then** `train` runs.
3. **Given** the owner starts the workflow by hand on any branch, **When** it runs, **Then** `train`
   runs, so a risky branch can be trained in CI before its merge on request.
4. **Given** `train` fails on `main`, **When** the owner looks at the run, **Then** the failing
   commit is the one named by the run, and the failure is a defect handled through the Bugs group.

---

### User Story 3 - The training is run before the merge and the record shows it (Priority: P2)

Before a pull request that touches code is opened or marked ready, the author runs the training
suite locally with both extras on the training Python and records the result: which commit, which
Python, how many tests passed, failed or were skipped, how long it took. A reviewer reads the record
in the pull request.

**Why this priority**: it is what keeps the risk the owner accepted small, and the amended gate
rests on it.

**Independent Test**: read the pull request of this feature; it carries such a record for its own
head commit.

**Acceptance Scenarios**:

1. **Given** a pull request that touches code, **When** a reviewer opens it, **Then** its
   description holds a local-validation record that names the training suite, the commit it ran on
   and its result.
2. **Given** the local machine cannot install the training extra, **When** the author validates,
   **Then** the record says so plainly, and the owner can start the workflow by hand on the branch
   instead (Story 2, scenario 3); the record then names that run.

---

### User Story 4 - The constitution says what is done (Priority: P2)

The constitution's merge gate and its definition of local validation say where the pilot runs end
to end: locally before the merge, in continuous integration after it and before a release.

**Why this priority**: a rule that the repository visibly breaks is worse than a rule changed on
purpose; Principle and practice must agree after this pull request.

**Independent Test**: read the amended sections against `ci.yml`.

**Acceptance Scenarios**:

1. **Given** the amended constitution, **When** it is read beside `ci.yml`, **Then** no gate
   requires a job on pull requests that `ci.yml` does not run there.
2. **Given** the amendment, **When** its Sync Impact Report is read, **Then** it names the version
   bump (MINOR), the owner's decision of 2026-12-08, the accepted risk, and what stays unchanged.

### Edge Cases

- A pull request that changes `ci.yml` itself, the `train` extra's pins or the training code: still
  no `train` job on the pull request. The local record is what covers it; the owner may start the
  workflow by hand for it.
- Two merges in quick succession: each push to `main` runs `train`; a failure names its commit.
- The fast steps inside today's `train` job that do not need the training framework (the weight of
  the verify extra alone, the check that the verify extra stays out on the newest Python and that
  `quantize` then exits 4): they move to a fast job that runs on pull requests (FR-004). Recording
  the installed weight of `train+verify` needs the training extra and stays in `train`.
- The release workflow already runs the whole suite with both extras from the tag. A tag therefore
  trains twice (once in `ci.yml`, once in `release.yml`). Accepted: releases are rare, and the
  owner asked for the tag trigger.
- A tag push carries no file filter; `train` runs on it whatever the tag's commit changed.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The `train` job of `ci.yml` MUST NOT run on `pull_request` events.
- **FR-002**: The `train` job MUST run on a push to `main` that passes the workflow's existing file
  filter, on a push of a tag matching `v*`, and on a manual start (`workflow_dispatch`) on any
  branch.
- **FR-003**: Every other job of `ci.yml` MUST keep running on pull requests exactly as today (same
  file filter, same matrix, same commands).
- **FR-004**: Checks inside today's `train` job that need no training framework and protect a
  Principle XII promise — that the verify extra does not resolve on the newest supported Python and
  that `caravan quantize` then exits 4 — MUST keep running on pull requests, in a separate job that
  is fast (under one minute) and installs no training framework. The report of the verify extra's
  installed weight alone moves with it; the weight of `train+verify` stays in `train`.
- **FR-005**: The constitution MUST be amended (MINOR) so that the merge gate for a change to a
  stage requires the pilot manifest to run end to end locally before the merge, recorded in the
  pull request, and in continuous integration on `main` after it; and the definition of local
  validation MUST name the training suite with both extras on the training Python as one of its
  parts. The amendment MUST be shown to the owner and approved before it is written into the file.
- **FR-006**: The amendment MUST carry a Sync Impact Report in the file's existing style: version
  change, bump rationale, source (owner, 2026-12-08), modified sections, what stays unchanged on
  purpose, the accepted risk, and follow-ups.
- **FR-007**: The local-validation record MUST state, for the training suite: the commit, the
  Python version, passed/failed/skipped counts, the duration, and that the numbers are `measured`
  (Principle IV). It lives in the pull request description; this feature's tasks file holds the
  same record for this feature.
- **FR-008**: The comments at the top of `ci.yml` and of the `train` job MUST say when `train` runs
  and why, and where the pre-merge training is recorded instead.
- **FR-009**: Amendment and workflow change MUST be in one pull request (this feature's).
- **FR-010**: Places in the repository that state the old rule as fact (for example comments or
  documentation saying training runs on every pull request) MUST be updated in the same pull
  request, or listed as follow-ups in the Sync Impact Report.

### Key Entities

- **Local-validation record**: a short block in a pull request description — commit, environments,
  per environment the command, result counts, duration, provenance label.
- **Amendment**: the constitution text change plus its Sync Impact Report, the next MINOR version after `main` at merge time.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A pull request that touches code finishes its `ci.yml` checks in under 2 minutes of
  wall time (today 10–15 minutes), measured on this feature's own pull request.
- **SC-002**: The CI minutes of a pull request run fall by at least 80 % against today's run of
  `ci.yml` on a code change.
- **SC-003**: After the merge, the first run of `ci.yml` on `main` runs `train` and it passes.
- **SC-004**: This feature's pull request carries a local-validation record that includes the
  training suite on its head commit.
- **SC-005**: Read side by side, the amended constitution and `ci.yml` contain no gate that the
  workflow contradicts.

## Assumptions

- The fast jobs' durations (under 30 s each, as the assignment states) are taken from the owner's
  observation; the plan measures them against this feature's own run.
- The training Python is 3.13 (the window of the `train` extra), as in today's `train` job.
- Path filters do not apply to tag pushes in GitHub Actions; the plan confirms this from the
  documentation.
- Whoever validates locally can install the `train` extra; where not, the manual start covers it
  (Story 3, scenario 2).
- A failure of `train` on `main` is handled as a defect through the Bugs group; no automatic revert
  is added.
- No new dependency, extra, verb, budget or manifest change is involved (Principles V, IX, XII
  unaffected beyond the CI wiring of their existing checks).

## Constitution Touchpoints

- **Development Workflow & Quality Gates** (merge gate for a change to a stage): amended, FR-005.
- **Resources & Cost Discipline** (definition of local validation; CI minutes spent where they
  verify code): amended to name the training suite; this feature is an application of the
  minutes rule.
- **Principle IV**: the local record and the measured durations carry `measured`.
- **Principle XII**: its 3.15 check keeps running on pull requests (FR-004); the install budget and
  the layering test keep their own jobs, unchanged.
- **Principle XI**: not touched; no model is selected or evaluated by a session.
- **Gate before a framework release** ("the pilot manifest runs green"): unchanged; `release.yml`
  and the tag trigger both cover it.
