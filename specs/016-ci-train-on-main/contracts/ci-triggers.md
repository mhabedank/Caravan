# Contract: when each job of `ci.yml` runs

| Event | file filter | lint | test (3.13–3.15) | measure | authoring | clean-environment | install-budget | extras-window | train |
|---|---|---|---|---|---|---|---|---|---|
| `pull_request`, code touched | yes | run | run | run | run | run | run | run | **skipped** |
| `pull_request`, documentation only | yes | — | — | — | — | — | — | — | — |
| `push` to `main`, code touched | yes | run | run | run | run | run | run | run | run |
| `push` to `main`, documentation only | yes | — | — | — | — | — | — | — | — |
| `push` of tag `v*` | **not applied** | run | run | run | run | run | run | run | run |
| `workflow_dispatch`, any branch | none | run | run | run | run | run | run | run | run |

"—": the workflow does not start. "skipped": the run starts and `train` is reported as skipped by
its condition, which GitHub treats as passing for a required check.

Held by `tests/unit/test_workflow_triggers.py`:

1. `on.push.branches == ["main"]`, `on.push.tags == ["v*"]`, `on.workflow_dispatch` present.
2. `on.push.paths == on.pull_request.paths` (unchanged lists).
3. `jobs.train.if == "github.event_name != 'pull_request'"`.
4. No other job carries an `if`.
5. `jobs.extras-window` exists, and no `run:` in it names the `train` extra.
6. No `run:` in `jobs.train` contains the 3.15 check (it lives in one place only).
