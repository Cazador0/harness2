from pathlib import Path

import pytest

from harness2_lite.benchmarks import sample_tasks
from harness2_lite.executors import MockExecutor, Rollout
from harness2_lite.harness import Harness
from harness2_lite.proposer import DOM, INV, HeuristicProposer
from harness2_lite.recursion import Probe, Refiner, blind_select
from harness2_lite.tasks import Task

TASK = Task.from_dict(sample_tasks("demo")[0])


@pytest.mark.parametrize("mode", ["parallel", "sequential"])
@pytest.mark.parametrize("k", [1, 2, 3])
def test_budget_identity_and_improvement(tmp_path: Path, mode: str, k: int) -> None:
    result = Refiner(TASK, MockExecutor(), HeuristicProposer(), tmp_path, k, 0).run(
        Harness.default(), mode
    )
    budget = result["budget"]
    assert budget["R"] == budget["expected_R"] == 1 + 3 * k
    assert budget["P"] == budget["expected_P"] == 3 * k
    assert len(result["final_gaps"]) < len(result["base_gaps"])
    assert result["lessons"]
    assert (tmp_path / "rollouts" / "base" / "trajectory.txt").exists()


def test_sequential_goes_deeper_than_parallel_at_same_budget(tmp_path: Path) -> None:
    par = Refiner(TASK, MockExecutor(), HeuristicProposer(), tmp_path / "p", 3, 0).run(
        Harness.default(), "parallel"
    )
    seq = Refiner(TASK, MockExecutor(), HeuristicProposer(), tmp_path / "s", 3, 0).run(
        Harness.default(), "sequential"
    )
    assert len(seq["final_gaps"]) < len(par["final_gaps"])


def test_inv_and_dom_edit_different_components() -> None:
    r = Rollout("", [], Path("."), ["read_all", "calc"])
    inv = HeuristicProposer().propose(TASK, Harness.default(), [r], INV, 0)
    dom = HeuristicProposer().propose(TASK, Harness.default(), [r], DOM, 0)
    assert "read every input file" in inv.harness.get("guardrails").lower()
    assert "bookkeeping:" in dom.harness.get("skills")


def test_blind_select_view_has_no_labels_or_scores() -> None:
    probes = [
        Probe("base", Harness.default(), Rollout("", [], Path("."), ["a", "b"])),
        Probe("comp1", Harness.default().with_line("skills", "x"), Rollout("", [], Path("."), [])),
        Probe("broken", Harness.default(), Rollout("", [], Path("."), [], ok=False)),
    ]
    pick = blind_select(probes, seed=1)
    assert pick["id_map"][pick["chosen_id"]] == "comp1"
    for entry in pick["view"]:
        assert set(entry) == {"id", "ok", "gaps", "harness_size"}
        assert entry["id"] not in {"base", "comp1", "broken"}
