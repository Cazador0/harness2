"""Turn judged runs into a Markdown report and a JSON summary."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from harness2_lite.util import read_json


def _mean(values: list[float]) -> float | None:
    return sum(values) / len(values) if values else None


def _pct(value: float | None) -> str:
    return "n/a" if value is None else f"{value:.0%}"


def _delta(a: float | None, b: float | None) -> str:
    return "n/a" if a is None or b is None else f"{(b - a) * 100:+.0f} pts"


def collect(run_dir: Path) -> dict[str, Any]:
    run = read_json(run_dir / "run.json")
    if not run:
        raise FileNotFoundError(f"not a run folder: {run_dir}")
    ident = run["identity"]
    rows = []
    for tid in ident["task_ids"]:
        summary = read_json(run_dir / "tasks" / tid / "summary.json") or {"status": "not started"}
        judged = read_json(run_dir / "tasks" / tid / "judgement.json")
        row = {"task_id": tid, "domain": summary.get("domain", ""), "status": summary["status"]}
        if summary["status"] == "done":
            row.update(
                kept=summary["selection"]["chosen_label"],
                gaps_before=len(summary["base_gaps"]),
                gaps_after=len(summary["final_gaps"]),
                budget=summary["budget"],
                lessons=len(summary["lessons"]),
                started_from=summary.get("started_from", ""),
            )
        if judged:
            row.update(
                base=judged["base"]["score"],
                final=judged["final"]["score"],
                base_all_pass=judged["base"]["all_pass"],
                final_all_pass=judged["final"]["all_pass"],
                skipped_criteria=judged["final"]["skipped"],
            )
        rows.append(row)
    scored = [r for r in rows if r.get("base") is not None and r.get("final") is not None]
    domains: dict[str, list[dict[str, Any]]] = {}
    for r in scored:
        domains.setdefault(r["domain"], []).append(r)
    done = [r for r in rows if r["status"] == "done"]
    return {
        "run": run_dir.name,
        "path": str(run_dir),
        "config": {
            k: ident[k] for k in ("benchmark", "executor", "mode", "k", "seed", "proposer", "carry")
        },
        "tasks": rows,
        "summary": {
            "tasks": len(rows),
            "done": len(done),
            "judged": len(scored),
            "base_mean": _mean([r["base"] for r in scored]),
            "final_mean": _mean([r["final"] for r in scored]),
            "final_all_pass": sum(1 for r in scored if r["final_all_pass"]),
            "rollouts": sum(r["budget"]["R"] for r in done),
            "proposals": sum(r["budget"]["P"] for r in done),
        },
        "domains": {
            d: {
                "tasks": len(rs),
                "base_mean": _mean([r["base"] for r in rs]),
                "final_mean": _mean([r["final"] for r in rs]),
            }
            for d, rs in sorted(domains.items())
        },
    }


def render(reports: list[dict[str, Any]]) -> str:
    out = ["# Harness2 report", ""]
    out += [
        (
            "| Run | Benchmark | Mode | k | Tasks done | Base score | Final score | Change "
            "| All criteria pass | Rollouts | Proposals |"
        ),
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for rep in reports:
        s, c = rep["summary"], rep["config"]
        out.append(
            f"| {rep['run']} | {c['benchmark']} | {c['mode']} | {c['k']} | {s['done']}/{s['tasks']} "
            f"| {_pct(s['base_mean'])} | {_pct(s['final_mean'])} "
            f"| {_delta(s['base_mean'], s['final_mean'])} | {s['final_all_pass']}/{s['judged']} "
            f"| {s['rollouts']} | {s['proposals']} |"
        )
    for rep in reports:
        out += [
            "",
            f"## {rep['run']}",
            "",
            "| Task | Domain | Status | Kept | Open gaps | Base | Final | Change | Started from |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
        for r in rep["tasks"]:
            gaps = f"{r['gaps_before']} → {r['gaps_after']}" if "gaps_before" in r else ""
            out.append(
                f"| {r['task_id']} | {r['domain']} | {r['status']} | {r.get('kept', '')} | {gaps} "
                f"| {_pct(r.get('base'))} | {_pct(r.get('final'))} "
                f"| {_delta(r.get('base'), r.get('final'))} | {r.get('started_from', '')} |"
            )
        if rep["domains"]:
            out += ["", "| Domain | Tasks | Base | Final |", "|---|---|---|---|"]
            for d, v in rep["domains"].items():
                out.append(
                    f"| {d} | {v['tasks']} | {_pct(v['base_mean'])} | {_pct(v['final_mean'])} |"
                )
        skipped = sum(r.get("skipped_criteria", 0) for r in rep["tasks"])
        if skipped:
            out += [
                "",
                (
                    f"{skipped} rubric items were skipped because they need a judge model "
                    "(set H2_LLM_BASE_URL and H2_LLM_MODEL, then run `h2 judge` again)."
                ),
            ]
        unjudged = rep["summary"]["done"] - rep["summary"]["judged"]
        if unjudged:
            out += [
                "",
                f"{unjudged} finished tasks have no score yet; run `h2 judge {rep['path']}`.",
            ]
    out += [
        "",
        (
            "Scores come from the hidden rubric, applied only after the harness was chosen. "
            "Selection itself saw anonymous ids and trajectories, never scores."
        ),
    ]
    return "\n".join(out) + "\n"
