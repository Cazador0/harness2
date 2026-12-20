import json
from pathlib import Path

import pytest
from conftest import quiet

from harness2_lite.runner import RunConfig, RunConflict, judge_run, run_benchmark
from harness2_lite.util import read_json


def test_run_judge_and_library_carry(ws) -> None:
    run = run_benchmark(ws, RunConfig("demo", k=2), log=quiet)
    second = read_json(run / "tasks" / "demo-payroll" / "summary.json")
    assert second["started_from"] == "library"
    lib = read_json(run / "library" / "bookkeeping.json")
    assert lib["tasks"] == ["demo-expenses", "demo-payroll"] and lib["lessons"]
    results = judge_run(ws, run, log=quiet)
    for tid, out in results.items():
        assert out["final"]["score"] > out["base"]["score"], tid


def test_resume_skips_done_and_redoes_unfinished(ws) -> None:
    run = run_benchmark(ws, RunConfig("demo", k=1), log=quiet)
    summary = run / "tasks" / "demo-payroll" / "summary.json"
    summary.write_text(json.dumps({"task_id": "demo-payroll", "status": "running"}))
    lines: list[str] = []
    run_benchmark(ws, RunConfig("demo", k=1), log=lines.append)
    assert any("demo-expenses: already done" in ln for ln in lines)
    assert read_json(summary)["status"] == "done"


def test_incompatible_config_is_refused_until_tagged(ws) -> None:
    run_benchmark(ws, RunConfig("demo", k=1), log=quiet)
    ws.harness().with_line("memory", "changed").save(ws.harness_dir)
    with pytest.raises(RunConflict, match="harness_fingerprint"):
        run_benchmark(ws, RunConfig("demo", k=1), log=quiet)
    tagged = run_benchmark(ws, RunConfig("demo", k=1, tag="v2"), log=quiet)
    assert tagged.name == "mock-parallel-k1-s0-v2"


def test_failed_task_is_recorded_and_retried(ws, monkeypatch) -> None:
    from harness2_lite import recursion

    real = recursion.Refiner.run
    monkeypatch.setattr(
        recursion.Refiner, "run", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("boom"))
    )
    from harness2_lite import runner

    monkeypatch.setattr(runner, "Refiner", recursion.Refiner)
    run = run_benchmark(ws, RunConfig("demo", k=1), log=quiet)
    assert read_json(run / "tasks" / "demo-expenses" / "summary.json")["status"] == "failed"
    monkeypatch.setattr(recursion.Refiner, "run", real)
    run_benchmark(ws, RunConfig("demo", k=1), log=quiet)
    assert read_json(run / "tasks" / "demo-expenses" / "summary.json")["status"] == "done"


def test_no_carry_starts_every_task_from_workspace(ws) -> None:
    run = run_benchmark(ws, RunConfig("demo", k=1, carry=False), log=quiet)
    s = read_json(run / "tasks" / "demo-payroll" / "summary.json")
    assert s["started_from"] == "workspace harness"
    assert not (run / "library").exists()


def test_unknown_task_and_bad_k(ws) -> None:
    with pytest.raises(ValueError, match="unknown task ids"):
        run_benchmark(ws, RunConfig("demo"), task_ids=["nope"], log=quiet)
    run = run_benchmark(ws, RunConfig("demo", k=0), log=quiet)
    assert read_json(run / "tasks" / "demo-expenses" / "summary.json")["status"] == "failed"
    assert isinstance(run, Path)
