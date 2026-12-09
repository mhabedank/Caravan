# Quickstart: validating feature 016

## 1. The wiring, offline

```sh
uv run pytest tests/unit/test_workflow_triggers.py tests/unit/test_workflow_shell.py -q
```

Expected: all pass. They read `ci.yml` and hold the contract in
[contracts/ci-triggers.md](contracts/ci-triggers.md).

## 2. The local validation (the amended gate)

```sh
uv run ruff check src tests docs/_ext && uv run ruff format --check src tests docs/_ext
for py in 3.13 3.14 3.15; do
  uv run --python $py pytest tests/unit tests/contract tests/integration tests/layering -q
done
for py in 3.13 3.14; do
  uv run --python $py --extra verify pytest tests/verify tests/unit tests/contract -q
done
uv run --python 3.13 --extra authoring pytest tests/tui -q
uv venv --python 3.13 /tmp/train && VIRTUAL_ENV=/tmp/train uv pip install -e ".[train,verify]" pytest
VIRTUAL_ENV=/tmp/train /tmp/train/bin/python -m pytest tests -q
```

Record each summary line in the PR description ([data-model.md](data-model.md)).

## 3. On the pull request

Expected: `train` shows as skipped; `extras-window` runs and passes; the run's wall time is under
2 minutes (SC-001). Record the measured times.

## 4. After the merge

- The push to `main` runs `train`; it passes (SC-003).
- The next release tag runs `ci.yml` including `train` (confirms R1 for tags).
- Actions → ci → "Run workflow" on a branch runs `train` on that branch.
