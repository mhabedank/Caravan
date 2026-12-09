# Data Model: Training Runs on Main

No data of the framework changes. The one structured thing this feature introduces is a record.

## Local-validation record (in the pull request description)

| Field | Content | Rule |
|---|---|---|
| commit | the head commit the run was made on, short SHA | must equal the PR's head when it is marked ready |
| environment | e.g. `test` 3.13, `measure` 3.14, `train` 3.13 with `train,verify` | one row per environment of the CI matrix, plus the training suite |
| command | the command run | as in `ci.yml`, with `uv run --python …` or the venv path |
| result | passed / failed / skipped counts from pytest's summary | failed must be 0 |
| duration | wall time from pytest's summary | label `measured` |
| machine | where it ran (e.g. "cloud container", "owner's laptop") | free text |
| substitute | if the training suite could not be run locally: the URL of a manual `ci.yml` run on the branch | optional |

Rendered as a Markdown table under a heading `## Local validation`.
