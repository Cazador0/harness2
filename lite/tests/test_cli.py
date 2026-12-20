import subprocess
import sys
from pathlib import Path

import pytest

from harness2_lite.benchmarks import BENCHMARKS
from harness2_lite.cli import main


def test_demo_end_to_end_and_resume(tmp_path: Path, capsys) -> None:
    w = str(tmp_path / "ws")
    assert main(["demo", "-w", w]) == 0
    out = capsys.readouterr().out
    assert "check: READY" in out and "# Harness2 report" in out
    assert (tmp_path / "ws" / "report-demo.md").exists()
    assert main(["demo", "-w", w]) == 0
    assert "already done, skipping" in capsys.readouterr().out


@pytest.mark.parametrize("bench", [b for b in BENCHMARKS if b != "demo"])
def test_full_workflow_for_each_benchmark(tmp_path: Path, capsys, bench: str) -> None:
    w = ["-w", str(tmp_path / "ws")]
    assert main(["setup", bench, *w]) == 0
    assert main(["check", bench, *w]) == 0
    assert main(["run", bench, "--mode", "sequential", "--k", "2", *w]) == 0
    run = tmp_path / "ws" / "runs" / bench / "mock-sequential-k2-s0"
    assert main(["judge", str(run), *w]) == 0
    assert main(["report", str(run), *w]) == 0
    assert (run / "report.md").exists() and (run / "report.json").exists()
    assert main(["status", *w]) == 0
    assert f"run {bench}/mock-sequential-k2-s0: " in capsys.readouterr().out


def test_check_reports_missing_executor(tmp_path: Path, capsys) -> None:
    w = ["-w", str(tmp_path / "ws")]
    assert main(["init", *w]) == 0
    assert main(["setup", "lab", *w]) == 0
    assert (
        main(
            [
                "check",
                "lab",
                "--executor",
                "command",
                "--command",
                "definitely-not-a-real-binary {prompt}",
                *w,
            ]
        )
        == 1
    )
    out = capsys.readouterr().out
    assert "NOT READY" in out and "not found on PATH" in out


def test_errors_are_short_messages(tmp_path: Path, capsys) -> None:
    w = ["-w", str(tmp_path / "ws")]
    assert main(["init", *w]) == 0
    assert main(["run", "lab", *w]) == 2
    assert "run `h2 setup` first" in capsys.readouterr().err


def test_fresh_and_tag_flags(tmp_path: Path) -> None:
    w = ["-w", str(tmp_path / "ws")]
    main(["setup", "demo", *w])
    assert main(["run", "demo", "--k", "1", *w]) == 0
    assert main(["run", "demo", "--k", "1", "--fresh", *w]) == 0
    assert main(["run", "demo", "--k", "1", "--tag", "b", "--limit", "1", *w]) == 0
    assert (tmp_path / "ws" / "runs" / "demo" / "mock-parallel-k1-s0-b").is_dir()


def test_module_entrypoint() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "harness2_lite", "benchmarks"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "jobbench" in proc.stdout and "workbuddy" in proc.stdout
