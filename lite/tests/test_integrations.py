"""Upstream importers, external command executors and the LLM client."""

import json
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import ClassVar

import pytest

from harness2_lite.benchmarks import import_tasks
from harness2_lite.executors import make_executor
from harness2_lite.harness import Harness
from harness2_lite.judge import score
from harness2_lite.llm import LLMClient
from harness2_lite.proposer import INV, LLMProposer, make_proposer
from harness2_lite.tasks import Task


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def test_import_jobbench_layout(tmp_path: Path) -> None:
    t = tmp_path / "dataset" / "accountant" / "task1"
    write(t / "task_folder" / "task.md", "Prepare the ledger.")
    write(t / "reference_files" / "ledger.csv", "a,b\n1,2\n")
    write(
        t / "rubric.json",
        json.dumps({"rubrics": [{"rubric": "Totals tie out", "weight": 3}]}),
    )
    write(tmp_path / "other.json", json.dumps({"not": "a rubric"}))
    tasks = import_tasks("jobbench", tmp_path)
    assert len(tasks) == 1
    task = Task.from_dict(tasks[0])
    assert task.domain == "accountant" and "ledger.csv" in task.files
    assert task.rubric == [{"kind": "llm", "rubric": "Totals tie out", "weight": 3.0}]


def test_import_lab_layout(tmp_path: Path) -> None:
    t = tmp_path / "tasks" / "employment" / "severance"
    write(
        t / "task.json",
        json.dumps(
            {
                "instructions": "Draft it.",
                "criteria": ["Mentions notice", {"criterion": "Cites law"}],
            }
        ),
    )
    write(t / "facts.md", "facts")
    [task] = import_tasks("lab", tmp_path)
    assert task["domain"] == "employment" and task["files"] == {"facts.md": "facts"}
    assert [c["rubric"] for c in task["rubric"]] == ["Mentions notice", "Cites law"]


def test_import_workbuddy_layout(tmp_path: Path) -> None:
    t = tmp_path / "tasks" / "office" / "deck"
    write(t / "task.toml", 'title = "Make a deck"\n')
    write(t / "instruction.md", "Build slides.")
    [task] = import_tasks("workbuddy", tmp_path)
    assert task["domain"] == "office" and task["title"] == "Make a deck" and task["rubric"] == []


def test_import_errors(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="no lab tasks"):
        import_tasks("lab", tmp_path)
    with pytest.raises(ValueError, match="no upstream"):
        import_tasks("demo", tmp_path)


AGENT = """
import pathlib, sys
prompt = pathlib.Path(sys.argv[1]).read_text()
rules = pathlib.Path("AGENTS.md").read_text()
inputs = sorted(p.name for p in pathlib.Path("inputs").iterdir())
pathlib.Path("answer.md").write_text("inputs: " + ",".join(inputs))
print("saw rules:", "Guardrails" in rules, "| prompt mentions inputs:", "./inputs" in prompt)
"""


def test_command_executor_prepares_workdir(tmp_path: Path) -> None:
    script = tmp_path / "agent.py"
    script.write_text(AGENT)
    ex = make_executor("command", f"{sys.executable} {script} {{prompt_file}}")
    assert ex.available()[0]
    task = Task(
        "t",
        "d",
        "T",
        "Do it.",
        {"a.txt": "x", "b.csv": "y"},
        "answer.md",
        [{"kind": "file_exists", "path": "answer.md"}],
    )
    r = ex.run(task, Harness.default(), tmp_path / "work")
    assert r.ok and "saw rules: True | prompt mentions inputs: True" in r.output
    assert (tmp_path / "work" / "answer.md").read_text() == "inputs: a.txt,b.csv"
    assert score(task, r.output, r.workdir)["all_pass"]


def test_command_executor_reports_failure(tmp_path: Path) -> None:
    ex = make_executor("command", f'{sys.executable} -c "import sys; sys.exit(3)"')
    r = ex.run(Task("t", "d", "T", "p"), Harness.default(), tmp_path / "w")
    assert not r.ok and "exit code 3" in r.error


def test_named_agent_executors_build_headless_commands() -> None:
    assert make_executor("opencode").template[:2] == ["opencode", "run"]
    codex = make_executor("codex").template
    assert codex[:2] == ["codex", "exec"] and "--sandbox" in codex and "-o" in codex
    with pytest.raises(ValueError):
        make_executor("command")


class _Stub(BaseHTTPRequestHandler):
    replies: ClassVar[list[str]] = []
    seen: ClassVar[list[dict]] = []

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        _Stub.seen.append(body)
        payload = json.dumps({"choices": [{"message": {"content": _Stub.replies.pop(0)}}]})
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(payload.encode())

    def log_message(self, *args) -> None:
        pass


@pytest.fixture
def stub_llm(monkeypatch):
    server = HTTPServer(("127.0.0.1", 0), _Stub)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    monkeypatch.setenv("H2_LLM_BASE_URL", f"http://127.0.0.1:{server.server_port}/v1")
    monkeypatch.setenv("H2_LLM_MODEL", "stub-model")
    _Stub.replies, _Stub.seen = [], []
    yield _Stub
    server.shutdown()
    server.server_close()


def test_llm_proposer_and_judge_use_the_model(stub_llm, tmp_path: Path) -> None:
    task = Task(
        "t",
        "legal",
        "T",
        "Review it.",
        {},
        None,
        [{"kind": "llm", "rubric": "HIDDEN RUBRIC TEXT"}],
    )
    stub_llm.replies = [
        'Sure: {"component": "skills", "line": "legal: check governing law.", "note": "n"}',
        '{"verdict": "PASS", "reason": "ok"}',
    ]
    proposer = make_proposer("llm")
    assert isinstance(proposer, LLMProposer)
    prop = proposer.propose(task, Harness.default(), [], INV, 0)
    assert "legal: check governing law." in prop.harness.get("skills")
    assert "HIDDEN RUBRIC TEXT" not in json.dumps(stub_llm.seen[0])
    assert stub_llm.seen[0]["model"] == "stub-model"
    result = score(task, "answer", tmp_path, LLMClient.from_env())
    assert result["score"] == 1.0 and result["skipped"] == 0


def test_llm_proposer_rejects_bad_edit(stub_llm) -> None:
    stub_llm.replies = ['{"component": "nonsense", "line": "x"}']
    with pytest.raises(ValueError, match="unusable edit"):
        make_proposer("llm").propose(Task("t", "d", "T", "p"), Harness.default(), [], INV, 0)


def test_llm_proposer_needs_config(monkeypatch) -> None:
    monkeypatch.delenv("H2_LLM_BASE_URL", raising=False)
    with pytest.raises(ValueError, match="H2_LLM_BASE_URL"):
        make_proposer("llm")
