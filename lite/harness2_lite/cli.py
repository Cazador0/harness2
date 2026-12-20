"""`h2`: set up, check, run, judge and report harness-improvement benchmarks."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

from harness2_lite import __version__
from harness2_lite.benchmarks import BENCHMARKS, get_benchmark, import_tasks, sample_tasks
from harness2_lite.executors import EXECUTORS, make_executor
from harness2_lite.llm import LLMClient
from harness2_lite.recursion import MODES
from harness2_lite.report import collect, render
from harness2_lite.runner import RunConfig, RunConflict, judge_run, run_benchmark
from harness2_lite.tasks import Task, load_tasks
from harness2_lite.util import read_json, write_json
from harness2_lite.workspace import Workspace


def _ws(args: argparse.Namespace) -> Workspace:
    return Workspace(Path(args.workspace))


def cmd_benchmarks(args: argparse.Namespace) -> int:
    for b in BENCHMARKS.values():
        print(f"{b.name:<10} {b.family:<16} {b.title}")
        print(f"{'':<27} {b.description}")
        for url in b.upstream:
            print(f"{'':<27} upstream: {url}")
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    ws = _ws(args)
    created = ws.init()
    print(("Created" if created else "Already set up:") + f" workspace at {ws.root}")
    print(f"  Edit the starting harness in {ws.harness_dir}/ and defaults in {ws.config_path}")
    return 0


def setup(ws: Workspace, name: str, source: str | None) -> list[Task]:
    bench = get_benchmark(name)
    ws.init()
    raw = import_tasks(name, Path(source)) if source else sample_tasks(name)
    tasks = [Task.from_dict({**t, "family": bench.family}) for t in raw]
    write_json(
        ws.tasks_path(name),
        {
            "benchmark": name,
            "source": source or "bundled samples",
            "tasks": [t.to_dict() for t in tasks],
        },
    )
    return tasks


def cmd_setup(args: argparse.Namespace) -> int:
    ws = _ws(args)
    tasks = setup(ws, args.benchmark, args.source)
    domains = sorted({t.domain for t in tasks})
    origin = args.source or "bundled offline samples"
    print(f"Set up {args.benchmark}: {len(tasks)} tasks from {origin} ({', '.join(domains)})")
    print(f"  Next: h2 check {args.benchmark}")
    return 0


def check(
    ws: Workspace, name: str, executor: str, command: str | None, proposer: str
) -> list[tuple[str, bool, str]]:
    bench = get_benchmark(name)
    rows: list[tuple[str, bool, str]] = []
    rows.append(("workspace", ws.exists(), str(ws.root) if ws.exists() else "run `h2 init`"))
    try:
        ws.harness()
        rows.append(("starting harness", True, str(ws.harness_dir)))
    except FileNotFoundError as exc:
        rows.append(("starting harness", False, str(exc)))
    tasks: list[Task] = []
    try:
        tasks = load_tasks(ws.tasks_path(name))
        rows.append(("tasks", bool(tasks), f"{len(tasks)} tasks in {ws.tasks_path(name)}"))
    except (FileNotFoundError, ValueError) as exc:
        rows.append(("tasks", False, f"{exc}"))
    try:
        ok, where = make_executor(executor, command).available()
        rows.append((f"executor {executor}", ok, where))
    except ValueError as exc:
        rows.append((f"executor {executor}", False, str(exc)))
    llm = LLMClient.from_env()
    if proposer == "llm":
        rows.append(
            (
                "proposer llm",
                llm is not None,
                llm.model if llm else "set H2_LLM_BASE_URL and H2_LLM_MODEL",
            )
        )
    llm_items = sum(1 for t in tasks for c in t.rubric if c["kind"] == "llm")
    if llm_items:
        rows.append(
            (
                "judge model (optional)",
                True,
                llm.model if llm else f"not set; {llm_items} rubric items will be skipped",
            )
        )
    unscored = [t.id for t in tasks if not t.rubric]
    if unscored:
        rows.append(
            (
                "local rubric (optional)",
                True,
                f"{len(unscored)} tasks have none; score them with the upstream verifier",
            )
        )
    source = (read_json(ws.tasks_path(name)) or {}).get("source", "")
    if source and source != "bundled samples":
        for tool in bench.upstream_needs:
            found = shutil.which(tool)
            rows.append(
                (f"tool {tool}", found is not None, found or "not on PATH (upstream needs it)")
            )
    return rows


def cmd_check(args: argparse.Namespace) -> int:
    ws = _ws(args)
    cfg = ws.config()
    executor = args.executor or cfg["executor"]
    rows = check(ws, args.benchmark, executor, args.command, args.proposer or cfg["proposer"])
    for label, ok, detail in rows:
        print(f"  [{'ok' if ok else '!!'}] {label:<24} {detail}")
    ready = all(ok for _, ok, _ in rows)
    print(f"{args.benchmark}: {'READY' if ready else 'NOT READY'}")
    if ready:
        print(f"  Next: h2 run {args.benchmark} --mode parallel --k {cfg['k']}")
    return 0 if ready else 1


def _config(args: argparse.Namespace, ws: Workspace) -> RunConfig:
    cfg = ws.config()
    return RunConfig(
        benchmark=args.benchmark,
        executor=args.executor or cfg["executor"],
        mode=args.mode or cfg["mode"],
        k=args.k if args.k is not None else int(cfg["k"]),
        seed=args.seed if args.seed is not None else int(cfg["seed"]),
        proposer=args.proposer or cfg["proposer"],
        carry=cfg["carry"] if args.carry is None else args.carry,
        command=args.command,
        timeout=float(args.timeout or cfg["timeout"]),
        tag=args.tag or "",
    )


def cmd_run(args: argparse.Namespace) -> int:
    ws = _ws(args)
    rc = _config(args, ws)
    run_dir = ws.runs_dir(rc.benchmark) / rc.run_name()
    if args.fresh and run_dir.exists():
        shutil.rmtree(run_dir)
        print(f"Removed previous run {run_dir}")
    print(f"Running {rc.benchmark} with {rc.executor}, {rc.mode} refinement, k={rc.k}")
    ids = args.tasks.split(",") if args.tasks else None
    run_dir = run_benchmark(ws, rc, ids, args.domain, args.limit)
    print(f"  Results in {run_dir}")
    print(f"  Next: h2 judge {run_dir}")
    return 0


def cmd_judge(args: argparse.Namespace) -> int:
    ws = _ws(args)
    for run in args.runs:
        print(f"Judging {run}")
        judge_run(ws, Path(run))
    print(f"  Next: h2 report {' '.join(args.runs)}")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    reports = [collect(Path(r)) for r in args.runs]
    text = render(reports)
    out = Path(args.out) if args.out else Path(args.runs[0]) / "report.md"
    out.write_text(text, encoding="utf-8")
    write_json(out.with_suffix(".json"), reports)
    print(text)
    print(f"Saved {out} and {out.with_suffix('.json')}")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    ws = _ws(args)
    if not ws.exists():
        print(f"No workspace at {ws.root}; run `h2 init` or `h2 demo`.")
        return 1
    print(f"Workspace {ws.root}")
    for name in BENCHMARKS:
        path = ws.tasks_path(name)
        if path.exists():
            data = read_json(path)
            print(f"  {name}: {len(data['tasks'])} tasks ({data['source']})")
    runs = sorted(p.parent for p in ws.runs_dir().glob("*/*/run.json"))
    for run in runs:
        rep = collect(run)
        s = rep["summary"]
        print(
            f"  run {rep['config']['benchmark']}/{run.name}: {s['done']}/{s['tasks']} done, "
            f"{s['judged']} judged"
        )
    if not runs:
        print("  no runs yet")
    return 0


def cmd_demo(args: argparse.Namespace) -> int:
    ws = _ws(args)
    print(f"== Harness2 demo: {args.benchmark} with the offline mock agent (no keys needed)")
    tasks = setup(ws, args.benchmark, None)
    print(f"== setup: {len(tasks)} tasks in {ws.tasks_path(args.benchmark)}")
    rows = check(ws, args.benchmark, "mock", None, "heuristic")
    if not all(ok for _, ok, _ in rows):
        for label, ok, detail in rows:
            print(f"  [{'ok' if ok else '!!'}] {label}: {detail}")
        return 1
    print("== check: READY")
    run_dirs = []
    for mode in MODES:
        print(f"== run: {mode} refinement, k={args.k}")
        rc = RunConfig(benchmark=args.benchmark, mode=mode, k=args.k)
        run_dirs.append(run_benchmark(ws, rc))
    print("== judge")
    for run in run_dirs:
        print(f"-- {run.name}")
        judge_run(ws, run)
    print("== report")
    reports = [collect(r) for r in run_dirs]
    text = render(reports)
    out = ws.root / f"report-{args.benchmark}.md"
    out.write_text(text, encoding="utf-8")
    write_json(out.with_suffix(".json"), reports)
    print(text)
    print(f"Saved {out}. Run the demo again and finished tasks are resumed, not redone.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument(
        "-w",
        "--workspace",
        default=os.environ.get("H2_WORKSPACE", "h2-work"),
        help="workspace folder (default: ./h2-work or $H2_WORKSPACE)",
    )
    p = argparse.ArgumentParser(
        prog="h2", description="Test and improve an AI agent's harness on benchmark tasks."
    )
    p.add_argument("--version", action="version", version=f"h2 {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True, metavar="COMMAND")
    bench_names = list(BENCHMARKS)

    s = sub.add_parser("benchmarks", parents=[common], help="list benchmark workflows")
    s.set_defaults(func=cmd_benchmarks)
    s = sub.add_parser("init", parents=[common], help="create a workspace")
    s.set_defaults(func=cmd_init)
    s = sub.add_parser("setup", parents=[common], help="load a benchmark's tasks")
    s.add_argument("benchmark", choices=bench_names)
    s.add_argument("--source", help="folder with downloaded upstream data (default: samples)")
    s.set_defaults(func=cmd_setup)

    def exec_opts(s: argparse.ArgumentParser) -> None:
        s.add_argument("--executor", choices=EXECUTORS, help="agent to run (default: mock)")
        s.add_argument(
            "--command", help="template for --executor command, e.g. 'tool {prompt_file}'"
        )
        s.add_argument("--proposer", choices=("heuristic", "llm"), help="who edits the harness")

    s = sub.add_parser("check", parents=[common], help="check a benchmark is ready to run")
    s.add_argument("benchmark", choices=bench_names)
    exec_opts(s)
    s.set_defaults(func=cmd_check)

    s = sub.add_parser("run", parents=[common], help="run tasks with recursive refinement")
    s.add_argument("benchmark", choices=bench_names)
    exec_opts(s)
    s.add_argument("--mode", choices=MODES, help="parallel or sequential (default: parallel)")
    s.add_argument("--k", type=int, help="refinement width or depth (default: 2)")
    s.add_argument("--seed", type=int)
    s.add_argument("--tag", help="name for a separate run with the same settings")
    s.add_argument("--tasks", help="comma-separated task ids")
    s.add_argument("--domain", help="only tasks in this domain")
    s.add_argument("--limit", type=int, help="first N tasks only")
    s.add_argument("--timeout", type=float, help="seconds per rollout for external agents")
    s.add_argument(
        "--no-carry",
        dest="carry",
        action="store_false",
        default=None,
        help="start every task from the workspace harness",
    )
    s.add_argument("--fresh", action="store_true", help="delete this run's results and start over")
    s.set_defaults(func=cmd_run)

    s = sub.add_parser("judge", parents=[common], help="score base and final results")
    s.add_argument("runs", nargs="+", help="run folders")
    s.set_defaults(func=cmd_judge)
    s = sub.add_parser("report", parents=[common], help="write a Markdown and JSON report")
    s.add_argument("runs", nargs="+", help="run folders")
    s.add_argument("--out", help="report path (default: <first run>/report.md)")
    s.set_defaults(func=cmd_report)
    s = sub.add_parser("status", parents=[common], help="show benchmarks and runs")
    s.set_defaults(func=cmd_status)
    s = sub.add_parser("demo", parents=[common], help="run the full loop offline")
    s.add_argument("--benchmark", choices=bench_names, default="demo")
    s.add_argument("--k", type=int, default=2)
    s.set_defaults(func=cmd_demo)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except (RunConflict, FileNotFoundError, ValueError, RuntimeError) as exc:
        print(f"h2: error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
