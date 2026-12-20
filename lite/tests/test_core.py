from pathlib import Path

import pytest

from harness2_lite.benchmarks import BENCHMARKS, sample_tasks
from harness2_lite.executors import TRIGGERS, MockExecutor
from harness2_lite.harness import COMPONENTS, Harness, added_lines, compose
from harness2_lite.judge import score
from harness2_lite.tasks import Task


def demo_task() -> Task:
    return Task.from_dict(sample_tasks("demo")[0])


def full_harness() -> Harness:
    h = Harness.default()
    for phrase in TRIGGERS.values():
        h = h.with_line("guardrails", f"Always {phrase}.")
    return h


def test_harness_roundtrip_and_fingerprint(tmp_path: Path) -> None:
    h = Harness.default().with_line("skills", "bookkeeping: check totals.")
    h.save(tmp_path / "h")
    loaded = Harness.load(tmp_path / "h")
    assert loaded == h
    assert loaded.fingerprint() == h.fingerprint()
    assert h.fingerprint() != Harness.default().fingerprint()
    assert sorted(p.stem for p in (tmp_path / "h").glob("*.md")) == sorted(COMPONENTS)


def test_with_line_is_idempotent_and_compose_merges() -> None:
    base = Harness.default()
    a = base.with_line("guardrails", "rule A")
    assert a.with_line("guardrails", "rule A") is a
    b = base.with_line("skills", "skill B")
    merged = compose(a, b, base)
    assert {e["line"] for e in added_lines(base, merged)} == {"rule A", "skill B"}
    with pytest.raises(ValueError):
        base.with_line("nope", "x")


def test_task_validation_and_public_view_hides_rubric() -> None:
    task = demo_task()
    assert "rubric" not in task.public()
    with pytest.raises(ValueError):
        Task.from_dict({"id": "x", "domain": "d", "prompt": "p", "rubric": [{"kind": "magic"}]})


def test_all_bundled_samples_load() -> None:
    for name in BENCHMARKS:
        tasks = [Task.from_dict(t) for t in sample_tasks(name)]
        assert tasks and all(t.rubric for t in tasks)


def test_mock_base_harness_logs_gaps_and_scores_low(tmp_path: Path) -> None:
    task = demo_task()
    r = MockExecutor().run(task, Harness.default(), tmp_path / "w")
    assert r.gaps == ["read_all", "calc", "checklist", "risk", "cite", "save"]
    assert score(task, r.output, r.workdir)["score"] == 0.0


def test_mock_full_harness_has_no_gaps_and_passes(tmp_path: Path) -> None:
    for raw in [t for name in BENCHMARKS for t in sample_tasks(name)]:
        task = Task.from_dict(raw)
        r = MockExecutor().run(task, full_harness(), tmp_path / task.id)
        result = score(task, r.output, r.workdir)
        assert r.gaps == [], task.id
        assert result["all_pass"], (task.id, result["criteria"])


def test_judge_criteria_kinds(tmp_path: Path) -> None:
    (tmp_path / "out.md").write_text("hello")
    task = Task.from_dict(
        {
            "id": "t",
            "domain": "d",
            "prompt": "p",
            "rubric": [
                {"kind": "contains", "terms": ["Alpha", "beta"]},
                {"kind": "contains", "terms": ["zzz", "gamma"], "any": True},
                {"kind": "regex", "pattern": r"^Total"},
                {"kind": "number", "label": "Total cost", "value": 1234.5, "weight": 2},
                {"kind": "file_exists", "path": "out.md"},
                {"kind": "file_exists", "path": "missing.md"},
                {"kind": "min_words", "n": 100},
                {"kind": "llm", "rubric": "is good"},
            ],
        }
    )
    result = score(task, "alpha BETA gamma\nTotal cost in x.csv: 1,234.50", tmp_path)
    passed = [c["passed"] for c in result["criteria"]]
    assert passed == [True, True, True, True, True, False, False, None]
    assert result["skipped"] == 1
    assert result["score"] == pytest.approx(6 / 8)
    assert result["all_pass"] is False
