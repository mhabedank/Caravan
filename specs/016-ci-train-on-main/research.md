# Research: Training Runs on Main, Not on Every Pull Request

## R1 — How the triggers combine in GitHub Actions

Source: GitHub Docs, "Workflow syntax for GitHub Actions", read 2026-12-08.

- "Path filters are not evaluated for pushes of tags." A `push` trigger with `tags: ["v*"]` beside
  `branches: [main]` and `paths` therefore runs on a `v*` tag whatever the tag's commit changed.
- "If you define only `tags`/`tags-ignore` or only `branches`/`branches-ignore`, the workflow won't
  run for events affecting the undefined Git ref." Today's `ci.yml` defines only `branches`, so a
  tag push starts nothing; `tags` has to be added.
- "If you define both `branches`/`branches-ignore` and `paths`/`paths-ignore`, the workflow will
  only run when both filters are satisfied." Unchanged for pushes to `main`.
- `workflow_dispatch` has no path filter, and "only receives events when the workflow file is on
  the default branch". The manual start therefore works from the moment this feature is merged,
  for any branch chosen in the Actions tab.

The docs do not state in so many words how `branches` applies to a tag push when `tags` is also
set. The reading above (tag matches `tags`, paths not evaluated) is the documented behaviour of each
filter; T-verify after the merge records the first tag run (quickstart §4).

**Decision**: add `tags: ["v*"]` to `on.push` and an empty `workflow_dispatch:`; keep both `paths`
lists as they are.

## R2 — How `train` is kept off pull requests

**Decision**: a job-level condition, `if: github.event_name != 'pull_request'`.

**Rationale**: one line, readable, and it leaves the six fast jobs untouched (FR-003). A job skipped
by its condition is reported as *skipped*, not pending, and GitHub counts a skipped job as passing
for a required status check, so a branch rule naming `train` (if one exists) does not block merges.

**Alternatives rejected**:
- A second workflow file for `train` alone: duplicates the triggers and the setup, and splits what
  `test_workflow_shell.py` reads; more to keep in step for no gain.
- Dropping `pull_request` from the workflow and adding it to a separate fast workflow: same
  duplication, inverted.

## R3 — What leaves `train` for the fast job (clarification 1)

Today's `train` job has four steps after setup:

| Step | Needs the training framework? | Goes to |
|---|---|---|
| install the project with both extras | yes | `train` |
| record what each extra weighs — `train+verify` part | yes | `train` |
| record what each extra weighs — `verify` alone on 3.14 | no | new job `extras-window` |
| the verify extra does not resolve on 3.15, and `quantize` exits 4 | no | new job `extras-window` |
| the whole suite, both extras | yes | `train` |

**Decision**: a new job `extras-window` (one runner, Python 3.14 and 3.15 installed by uv, no
training extra) that prints the verify extra's weight on 3.14 and runs the 3.15 check unchanged.
Its shell is moved verbatim, so its behaviour is the same check in a smaller room.
`docs/ref/budgets.md` names the job that prints the verify-alone weight; that row changes from
"printed by the same job" to the new job.

**Estimate** (`estimated`, Principle IV): about 30–60 s — two Python installs, a 121 MiB extra and
a 9 MiB default install. Measured on this feature's pull request (SC-001).

## R4 — The amendment's bump and wording

**Decision**: MINOR, as the owner set it. The number is the next MINOR after `main` at merge time (PR #30 takes `main` to 4.5.0; feature 020 adds another), checked at the rebase. The gate is moved, not removed: the pilot
still runs end to end before the merge (locally, recorded) and in CI (on `main`, on a tag, on
request). The Sync Impact Report says plainly that the CI part now follows the merge and that a
training failure can reach `main`, which the owner accepted on 2026-12-08.

**Alternative noted, not taken**: calling it MAJOR on the grounds that a merge gate is weakened.
Governance reserves MAJOR for principles removed or redefined and for governance rules changing
incompatibly; a quality gate in the workflow section is neither, and the owner decided the bump.

Full proposed text: [contracts/amendment.md](contracts/amendment.md). It is written
into `.specify/memory/constitution.md` only after the owner approves it (FR-005).

## R5 — A test that holds the wiring

**Decision**: a unit test, `tests/unit/test_workflow_triggers.py`, that reads `ci.yml` and asserts:
`train` carries the condition excluding `pull_request`; `on.push` has `tags` with `v*` and
`on` has `workflow_dispatch`; `extras-window` exists, has no condition, and installs no `train`
extra; every other job has no `if`. It is the same kind of plumbing check as
`tests/unit/test_workflow_shell.py`, runs in the fast `test` job, and costs milliseconds.

**Rationale**: the contract (FR-001…FR-004) is otherwise checked only by reading YAML in review; a
later edit that drops the `if` would silently restore the 15-minute pull requests, or one that adds
it elsewhere would silently drop a check.

## R6 — Places that state the old rule

Searched `README.md`, `docs/`, `.github/`, `CLAUDE.md` for statements that training runs on every
pull request or that local validation is only the CI matrix:

- `.github/workflows/ci.yml` header comment ("any change that touches code brings the `train` job
  back") — rewritten (FR-008).
- `docs/ref/budgets.md` table — the verify-alone weight row names the new job.
- `.specify/memory/constitution.md` — the amendment.
- Past specs' tasks files describe local validation as it was then; they are records and stay.
- `docs/releases/` — the Release session writes notes; the change is mentioned to it in the PR, not
  edited here.

## R7 — Local validation of this feature

This feature touches `.github/workflows/ci.yml` and adds a test, so it is a code change and the
local validation applies in its amended form: lint, format, the `test` suite on 3.13/3.14/3.15,
the `measure` suite on 3.13/3.14, the `authoring` suite, and the whole suite with
`train,verify` on 3.13. Run in this session's cloud container (local compute, Principle/Resources
first tier); results recorded `measured` in tasks.md and the PR description.
