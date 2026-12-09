"""When each job of the CI workflow runs (feature 016, contracts/ci-triggers.md).

The training job takes 10 to 15 minutes and every other job well under one, so it runs on `main`,
on a release tag and on a manual start, not on pull requests. The pre-merge training is part of the
local validation instead (constitution, Development Workflow & Quality Gates). A later edit that
drops the condition would quietly bring back the long pull requests; one that adds a condition
elsewhere would quietly drop a check. Both are caught here, in milliseconds.
"""

from __future__ import annotations

from pathlib import Path

from ruamel.yaml import YAML

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "ci.yml"
TRAIN_CONDITION = "github.event_name != 'pull_request'"


def workflow() -> dict:
    return YAML(typ="safe").load(WORKFLOW.read_text(encoding="utf-8"))


def triggers() -> dict:
    document = workflow()
    # YAML 1.1 reads a bare `on` as the boolean true; ruamel's safe loader reads YAML 1.2, but a
    # file that declared 1.1 would differ, so both keys are accepted.
    return document.get("on", document.get(True))


def run_blocks(job: dict) -> list[str]:
    return [step["run"] for step in job.get("steps", []) if "run" in step]


def test_push_runs_on_main_and_on_release_tags() -> None:
    push = triggers()["push"]
    assert push["branches"] == ["main"]
    assert push["tags"] == ["v*"]


def test_the_workflow_can_be_started_by_hand() -> None:
    assert "workflow_dispatch" in triggers()


def test_both_file_filters_are_the_same_list() -> None:
    on = triggers()
    assert on["push"]["paths"] == on["pull_request"]["paths"]


def test_train_does_not_run_on_pull_requests() -> None:
    assert workflow()["jobs"]["train"].get("if") == TRAIN_CONDITION


def test_no_other_job_is_conditional() -> None:
    jobs = workflow()["jobs"]
    conditional = [name for name, job in jobs.items() if name != "train" and "if" in job]
    assert conditional == []


def test_the_checks_that_need_no_framework_run_on_pull_requests() -> None:
    jobs = workflow()["jobs"]
    window = jobs["extras-window"]
    assert "if" not in window
    window_shell = "\n".join(run_blocks(window))
    assert "[train" not in window_shell and "train," not in window_shell
    assert "--python 3.15" in window_shell and "quantize" in window_shell
    train_shell = "\n".join(run_blocks(jobs["train"]))
    assert "--python 3.15" not in train_shell
