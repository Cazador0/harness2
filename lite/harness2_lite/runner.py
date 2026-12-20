"""Run a benchmark with resume, carry lessons across tasks, and judge afterwards.

Harnessing-level recursion: with ``carry`` on, the harness adopted on one task
becomes the starting harness for the next task in the same domain, and its
lessons are kept in the run's experience library.

Resume: each run folder stores its configuration in ``run.json``. Running the
same command again skips finished tasks and redoes unfinished or failed ones.
A different configuration in the same folder is refused; use ``--tag``.
"""

from __future__ import annotations

import time
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from harness2_lite.executors import make_executor
from harness2_lite.harness import Harness
from harness2_lite.judge import score
from harness2_lite.llm import LLMClient
from harness2_lite.proposer import make_proposer
from harness2_lite.recursion import Refiner
from harness2_lite.tasks import Task, load_tasks
from harness2_lite.util import read_json, stable_hash, write_json
from harness2_lite.workspace import Workspace


class RunConflict(Exception):
    pass


@dataclass(frozen=True)
class RunConfig:
    benchmark: str
    executor: str = "mock"
    mode: str = "parallel"
    k: int = 2
    seed: int = 0
    proposer: str = "heuristic"
    carry: bool = True
    command: str | None = None
    timeout: float = 900
    tag: str = ""

    def run_name(self) -> str:
        name = f"{self.executor}-{self.mode}-k{self.k}-s{self.seed}"
        return f"{name}-{self.tag}" if self.tag else name


def select_tasks(
    tasks: list[Task], ids: list[str] | None, domain: str | None, limit: int | None
) -> list[Task]:
    if ids:
        unknown = set(ids) - {t.id for t in tasks}
        if unknown:
            raise ValueError(f"unknown task ids: {', '.join(sorted(unknown))}")
        tasks = [t for t in tasks if t.id in ids]
    if domain:
        tasks = [t for t in tasks if t.domain == domain]
    if limit is not None:
        tasks = tasks[:limit]
    if not tasks:
        raise ValueError("no tasks selected")
    return tasks


def _identity(cfg: RunConfig, harness: Harness, tasks: list[Task]) -> dict[str, Any]:
    return {
        "benchmark": cfg.benchmark,
        "executor": cfg.executor,
        "command": cfg.command,
        "mode": cfg.mode,
        "k": cfg.k,
        "seed": cfg.seed,
        "proposer": cfg.proposer,
        "carry": cfg.carry,
        "harness_fingerprint": harness.fingerprint(),
        "task_ids": [t.id for t in tasks],
        "tasks_fingerprint": stable_hash([t.to_dict() for t in tasks]),
    }


def run_benchmark(
    ws: Workspace,
    cfg: RunConfig,
    task_ids: list[str] | None = None,
    domain: str | None = None,
    limit: int | None = None,
    log: Callable[[str], None] = print,
) -> Path:
    tasks = select_tasks(load_tasks(ws.tasks_path(cfg.benchmark)), task_ids, domain, limit)
    start = ws.harness()
    run_dir = ws.runs_dir(cfg.benchmark) / cfg.run_name()
    ident = _identity(cfg, start, tasks)
    saved = read_json(run_dir / "run.json")
    if saved is not None:
        diff = sorted(k for k in ident if saved.get("identity", {}).get(k) != ident[k])
        if diff:
            raise RunConflict(
                f"{run_dir} was started with a different setup ({', '.join(diff)} changed). "
                "Add --tag NAME to start a separate run, or --fresh to start this one over."
            )
    else:
        write_json(run_dir / "run.json", {"identity": ident, "created": time.time()})
        start.save(run_dir / "start_harness")

    executor = make_executor(cfg.executor, cfg.command, cfg.timeout)
    ok, where = executor.available()
    if not ok:
        raise RuntimeError(f"executor {cfg.executor} is not available: {where}")
    proposer = make_proposer(cfg.proposer)

    done = skipped = failed = 0
    for n, task in enumerate(tasks, 1):
        task_dir = run_dir / "tasks" / task.id
        summary_path = task_dir / "summary.json"
        prior = read_json(summary_path)
        if prior and prior.get("status") == "done":
            skipped += 1
            log(f"[{n}/{len(tasks)}] {task.id}: already done, skipping")
            continue
        lib_path = run_dir / "library" / f"{task.domain}.json"
        library = read_json(lib_path, {"harness": None, "lessons": [], "tasks": []})
        task_start = Harness(library["harness"]) if cfg.carry and library["harness"] else start
        write_json(summary_path, {"task_id": task.id, "domain": task.domain, "status": "running"})
        try:
            result = Refiner(task, executor, proposer, task_dir, cfg.k, cfg.seed).run(
                task_start, cfg.mode
            )
        except Exception as exc:  # noqa: BLE001  recorded so the run can resume and retry this task
            failed += 1
            write_json(
                summary_path,
                {
                    "task_id": task.id,
                    "domain": task.domain,
                    "status": "failed",
                    "error": f"{type(exc).__name__}: {exc}",
                },
            )
            log(f"[{n}/{len(tasks)}] {task.id}: FAILED: {exc}")
            continue
        chosen: Harness = result.pop("chosen_harness")
        chosen.save(task_dir / "chosen_harness")
        write_json(
            summary_path,
            {
                "task_id": task.id,
                "domain": task.domain,
                "status": "done",
                "started_from": "library" if task_start is not start else "workspace harness",
                **result,
            },
        )
        if cfg.carry:
            library["harness"] = chosen.parts
            library["lessons"] += [x for x in result["lessons"] if x not in library["lessons"]]
            library["tasks"].append(task.id)
            write_json(lib_path, library)
        done += 1
        sel = result["selection"]
        log(
            f"[{n}/{len(tasks)}] {task.id}: kept {sel['chosen_label']}; open gaps "
            f"{len(result['base_gaps'])} -> {len(result['final_gaps'])}; "
            f"R={result['budget']['R']} P={result['budget']['P']}"
        )
    log(f"run {run_dir.name}: {done} done, {skipped} resumed, {failed} failed")
    return run_dir


def judge_run(ws: Workspace, run_dir: Path, log: Callable[[str], None] = print) -> dict[str, Any]:
    ident = (read_json(run_dir / "run.json") or {}).get("identity")
    if not ident:
        raise FileNotFoundError(f"not a run folder: {run_dir}")
    tasks = {t.id: t for t in load_tasks(ws.tasks_path(ident["benchmark"]))}
    llm = LLMClient.from_env()
    results = {}
    for tid in ident["task_ids"]:
        summary = read_json(run_dir / "tasks" / tid / "summary.json")
        if not summary or summary.get("status") != "done":
            continue
        task = tasks[tid]
        out = {}
        for role, label in (("base", "base"), ("final", summary["selection"]["chosen_label"])):
            folder = run_dir / "tasks" / tid / "rollouts" / label
            out[role] = score(
                task, (folder / "output.md").read_text(encoding="utf-8"), folder / "work", llm
            )
        write_json(run_dir / "tasks" / tid / "judgement.json", out)
        results[tid] = out
        log(f"{tid}: base {_fmt(out['base']['score'])} -> final {_fmt(out['final']['score'])}")
    write_json(run_dir / "judgement.json", {"judged": len(results), "llm_judge": bool(llm)})
    return results


def _fmt(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.0%}"
