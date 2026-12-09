# Proposed amendment, next MINOR (for the owner's approval)

Version number: **not fixed here.** On 2026-12-08 `main` is at 4.4.0, PR #30 (feature 015) takes it
to 4.5.0, and feature 020 brings another MINOR. This amendment takes the next MINOR after whatever
`main` holds when this branch is rebased for its merge; written below as `4.N.0 → 4.(N+1).0`.

Status: **approved by the owner 2026-12-09 and written into `.specify/memory/constitution.md` as 4.5.0 → 4.6.0** (main was at 4.5.0 after PR #30).

## 1. Development Workflow & Quality Gates — the merge gate for a stage

Today:

> - Gate before merging a change to a stage: unit tests for the changed behaviour pass, and the
>   pilot manifest runs end to end through every implemented stage in continuous integration.

Proposed:

> - Gate before merging a change to a stage: unit tests for the changed behaviour pass in
>   continuous integration, and the pilot manifest runs end to end through every implemented stage
>   in the local validation, recorded in the pull request. Continuous integration runs the pilot end
>   to end again on `main` after the merge, on every release tag, and on a manual start for any
>   branch. A failure there is a defect, fixed before the next release.

## 2. Resources & Cost Discipline — local validation and the training job

Today (first sub-bullet of "Continuous-integration minutes are a cost …"):

> - one pull request per feature, opened when its implementation is built and the local validation
>   (lint, format, the whole suite in the environments of the CI matrix) has passed. Spec, plan,
>   tasks and analysis are committed and pushed to the feature branch without a pull request;

Proposed:

> - one pull request per feature, opened when its implementation is built and the local validation
>   has passed: lint, format, the whole suite in the environments of the CI matrix, and the whole
>   suite with every extra on the training extra's Python, which runs the pilot end to end. The
>   pull request's description records the local validation for its head commit — per environment
>   the command, the passed, failed and skipped counts and the duration, labelled `measured`. Spec,
>   plan, tasks and analysis are committed and pushed to the feature branch without a pull request;
> - the job that installs the training framework runs on a push to `main`, on a release tag and on
>   a manual start, not on pull requests. Every other job that verifies code runs on pull requests.
>   A check that needs no training framework is not kept in that job;

## 3. Sync Impact Report (prepended; the 4.4.0 report becomes "Previous report")

```text
Version change: 4.5.0 → 4.6.0
Bump rationale: MINOR. A merge gate is moved, not removed, and guidance on CI minutes is
materially expanded. Source: the owner, 2026-12-08 (option 2 of 3, via the Release session):
the `train` job takes 10–15 minutes while every other job takes under 30 seconds, and even a
change to `.gitignore` alone paid for it.

What changes: the pilot manifest still runs end to end before every merge of a change to a stage,
but locally, as part of the local validation, and recorded in the pull request. Continuous
integration runs it after the merge on `main`, on every release tag, and on a manual start.

Accepted risk: a pull request whose training breaks can be merged green; the failure shows on
`main` afterwards. The owner accepted this on 2026-12-08. It is kept small by the recorded local
run, and the manual start lets a risky branch be trained in CI before its merge.

Modified sections:
- Development Workflow & Quality Gates: the gate before merging a change to a stage.
- Resources & Cost Discipline: the local validation names the whole suite with every extra and
  is recorded in the pull request; a new bullet says when the training job runs.

Added sections: none. Removed sections: none.

Unchanged on purpose: unit tests in CI before every merge; the layering test and the install
budget before every merge (their jobs still run on pull requests); the gate before a framework
release ("the pilot manifest runs green", run by the release workflow and by CI on the tag);
the documentation rules; one pull request per feature; batching.

Follow-up (done in the same pull request, feature 016):
- .github/workflows/ci.yml: `train` gets `if: github.event_name != 'pull_request'`; `on.push`
  gains `tags: ["v*"]`; `workflow_dispatch` is added; the 3.15 check and the verify-alone weight
  move to a fast job `extras-window`.
- docs/ref/budgets.md: the verify-alone weight is printed by `extras-window`.
- tests/unit/test_workflow_triggers.py holds the wiring.
```

`**Last Amended**` becomes the merge date, `**Version**` the next MINOR.
