"""Benchmark registry, offline sample tasks and importers for upstream data.

Every benchmark ships a few offline sample tasks so it can be tried without
downloads or keys. To use the real task set, download it yourself (see
``upstream``) and import it with ``h2 setup <name> --source <folder>``.
The importers read the documented folder layouts and are tolerant of small
differences in file names; anything they cannot score locally is marked as
an ``llm`` criterion (needs a judge model) or left to the upstream verifier.
"""

from __future__ import annotations

import json
import tomllib
from collections.abc import Callable
from dataclasses import dataclass
from importlib import resources
from pathlib import Path
from typing import Any

TEXT_SUFFIXES = {".md", ".txt", ".csv", ".json", ".html", ".py", ".yaml", ".yml", ".xml", ".tsv"}
MAX_FILE_BYTES = 200_000
PROMPT_NAMES = (
    "task.md",
    "prompt.md",
    "instruction.md",
    "instructions.md",
    "task.txt",
    "prompt.txt",
    "README.md",
)


def _text_files(folder: Path, skip: set[str]) -> dict[str, str]:
    files = {}
    if not folder.is_dir():
        return files
    for path in sorted(folder.rglob("*")):
        if (
            path.is_file()
            and path.name not in skip
            and path.suffix.lower() in TEXT_SUFFIXES
            and path.stat().st_size <= MAX_FILE_BYTES
        ):
            files[path.relative_to(folder).as_posix()] = path.read_text(
                encoding="utf-8", errors="replace"
            )
    return files


def _first_prompt(folders: list[Path]) -> tuple[str, Path | None]:
    for folder in folders:
        for name in PROMPT_NAMES:
            path = folder / name
            if path.is_file():
                return path.read_text(encoding="utf-8", errors="replace").strip(), path
    return "", None


def _slug(*parts: str) -> str:
    return "-".join(p.strip().lower().replace(" ", "_").replace("/", "_") for p in parts if p)


def import_jobbench(source: Path) -> list[dict[str, Any]]:
    """JobBench: dataset/<occupation>/<task>/ with a prompt, reference_files/ and a
    rubric JSON holding ``{"rubrics": [{"rubric": ..., "weight": ...}]}``."""
    tasks = []
    for rubric_path in sorted(source.rglob("*.json")):
        try:
            data = json.loads(rubric_path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        if not isinstance(data, dict) or not isinstance(data.get("rubrics"), list):
            continue
        task_dir = rubric_path.parent
        prompt, _ = _first_prompt([task_dir, task_dir / "task_folder"])
        if not prompt:
            continue
        occupation = task_dir.parent.name
        files = _text_files(task_dir / "reference_files", set())
        rubric = [
            {"kind": "llm", "rubric": str(r.get("rubric", r)), "weight": float(r.get("weight", 1))}
            if isinstance(r, dict)
            else {"kind": "llm", "rubric": str(r)}
            for r in data["rubrics"]
        ]
        tasks.append(
            {
                "id": _slug("job", occupation, task_dir.name),
                "domain": occupation,
                "title": f"{occupation} / {task_dir.name}",
                "prompt": prompt,
                "files": files,
                "rubric": rubric,
            }
        )
    return tasks


def import_lab(source: Path) -> list[dict[str, Any]]:
    """LAB (Harvey Legal Agent Benchmark): tasks/<practice-area>/<task>/task.json."""
    tasks = []
    for task_json in sorted(source.rglob("task.json")):
        data = json.loads(task_json.read_text(encoding="utf-8"))
        prompt = next(
            (str(data[k]) for k in ("prompt", "instructions", "task", "question") if data.get(k)),
            "",
        )
        if not prompt:
            continue
        items = next((data[k] for k in ("rubric", "criteria", "rubrics") if data.get(k)), [])
        rubric = []
        for item in items:
            if isinstance(item, dict):
                text = next(
                    (
                        item[k]
                        for k in ("criterion", "rubric", "description", "text")
                        if item.get(k)
                    ),
                    json.dumps(item),
                )
                rubric.append(
                    {"kind": "llm", "rubric": str(text), "weight": float(item.get("weight", 1))}
                )
            else:
                rubric.append({"kind": "llm", "rubric": str(item)})
        task_dir = task_json.parent
        area = task_dir.parent.name
        tasks.append(
            {
                "id": _slug("lab", area, task_dir.name),
                "domain": area,
                "title": str(data.get("title") or task_dir.name),
                "prompt": prompt,
                "files": _text_files(task_dir, {"task.json"}),
                "rubric": rubric,
            }
        )
    return tasks


def import_workbuddy(source: Path) -> list[dict[str, Any]]:
    """WorkBuddy-Bench: <subset>/<task>/task.toml + instruction.md. Scoring needs the
    upstream Docker verifier, so imported tasks carry no local rubric."""
    tasks = []
    for toml_path in sorted(source.rglob("task.toml")):
        task_dir = toml_path.parent
        meta = tomllib.loads(toml_path.read_text(encoding="utf-8"))
        prompt, _ = _first_prompt([task_dir])
        if not prompt:
            continue
        subset = next((p for p in task_dir.parts if p in {"office", "web", "code"}), "workbuddy")
        tasks.append(
            {
                "id": _slug("wb", subset, task_dir.name),
                "domain": subset,
                "title": str(meta.get("title") or meta.get("name") or task_dir.name),
                "prompt": prompt,
                "files": _text_files(task_dir, {"task.toml", "instruction.md"}),
                "rubric": [],
            }
        )
    return tasks


@dataclass(frozen=True)
class Benchmark:
    name: str
    family: str
    title: str
    description: str
    upstream: tuple[str, ...]
    upstream_needs: tuple[str, ...]
    importer: Callable[[Path], list[dict[str, Any]]] | None


BENCHMARKS = {
    b.name: b
    for b in (
        Benchmark(
            "demo",
            "demo",
            "Demo bookkeeping tasks",
            "Two tiny tasks for a first run. No downloads, no keys.",
            (),
            (),
            None,
        ),
        Benchmark(
            "jobbench",
            "job",
            "JobBench (job work)",
            "Occupational tasks with weighted rubrics, judged per rubric item.",
            (
                "https://huggingface.co/datasets/JobBench/job-bench",
                "https://github.com/Job-Bench/job-bench-eval",
            ),
            (),
            import_jobbench,
        ),
        Benchmark(
            "lab",
            "legal",
            "LAB, Harvey Legal Agent Benchmark (legal work)",
            "Legal tasks by practice area; reports partial and all-pass scores.",
            ("https://github.com/harveyai/harvey-labs",),
            ("pandoc", "pdftotext"),
            import_lab,
        ),
        Benchmark(
            "workbuddy",
            "office-web-code",
            "WorkBuddy-Bench (office, web, code)",
            "Office, web and code tasks. Upstream scoring runs in Docker.",
            (
                "https://github.com/Tencent/workbuddy-bench",
                "https://huggingface.co/datasets/tencent/workbuddy-bench",
            ),
            ("docker",),
            import_workbuddy,
        ),
    )
}


def get_benchmark(name: str) -> Benchmark:
    if name not in BENCHMARKS:
        raise ValueError(f"unknown benchmark {name!r}; choose from {', '.join(BENCHMARKS)}")
    return BENCHMARKS[name]


def sample_tasks(name: str) -> list[dict[str, Any]]:
    text = resources.files("harness2_lite").joinpath("data", f"{name}.json").read_text("utf-8")
    return json.loads(text)["tasks"]


def import_tasks(name: str, source: Path) -> list[dict[str, Any]]:
    bench = get_benchmark(name)
    if bench.importer is None:
        raise ValueError(f"{name} has no upstream data to import")
    if not source.is_dir():
        raise FileNotFoundError(f"source folder not found: {source}")
    tasks = bench.importer(source)
    if not tasks:
        raise ValueError(f"no {name} tasks found under {source}; check the folder layout")
    return tasks
