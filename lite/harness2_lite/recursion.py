"""Task-level recursive refinement: Propose, Probe, Compose.

Both modes spend the same budget per task, so they can be compared fairly:
R = 1 + 3k rollouts and P = 3k proposer sessions.

* parallel:   k INV candidates and k DOM candidates all start from the base
              harness; candidate pair j is then composed. 1 + 2k + k rollouts.
* sequential: k rounds. Each round proposes one INV and one DOM edit on the
              current best harness, composes them, and keeps the best of the four.

Selection is blind: the selector sees anonymous ids and trajectory signals
(gap counts, errors, harness size). It never sees labels, rubrics or scores;
judging happens later, in ``h2 judge``.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from harness2_lite.executors import Executor, Rollout
from harness2_lite.harness import Harness, added_lines, compose
from harness2_lite.proposer import DOM, INV, Proposer
from harness2_lite.tasks import Task
from harness2_lite.util import write_json

MODES = ("parallel", "sequential")


@dataclass
class Probe:
    label: str
    harness: Harness
    rollout: Rollout
    note: str = ""


class Budget:
    def __init__(self, k: int) -> None:
        self.k = k
        self.rollouts = 0
        self.proposals = 0

    def as_dict(self) -> dict[str, int]:
        return {
            "R": self.rollouts,
            "expected_R": 1 + 3 * self.k,
            "P": self.proposals,
            "expected_P": 3 * self.k,
        }


def blind_select(probes: list[Probe], seed: int) -> dict[str, Any]:
    """Pick a probe using only anonymous trajectory signals."""
    order = list(range(len(probes)))
    random.Random(seed).shuffle(order)
    view = []
    id_map = {}
    for pos, i in enumerate(order):
        anon = f"c{pos + 1:02d}"
        id_map[anon] = probes[i].label
        r = probes[i].rollout
        view.append(
            {"id": anon, "ok": r.ok, "gaps": len(r.gaps), "harness_size": probes[i].harness.size()}
        )
    best = min(view, key=lambda v: (not v["ok"], v["gaps"], v["harness_size"]))
    why = f"{best['id']}: fewest open gaps ({best['gaps']}), then smallest harness"
    return {"chosen_id": best["id"], "id_map": id_map, "view": view, "why": why}


class Refiner:
    def __init__(
        self, task: Task, executor: Executor, proposer: Proposer, task_dir: Path, k: int, seed: int
    ) -> None:
        if k < 1:
            raise ValueError("k must be at least 1")
        self.task = task
        self.executor = executor
        self.proposer = proposer
        self.task_dir = task_dir
        self.k = k
        self.seed = seed
        self.budget = Budget(k)

    def probe(self, label: str, harness: Harness, note: str = "") -> Probe:
        folder = self.task_dir / "rollouts" / label
        rollout = self.executor.run(self.task, harness, folder / "work")
        self.budget.rollouts += 1
        harness.save(folder / "harness")
        (folder / "output.md").write_text(rollout.output, encoding="utf-8")
        (folder / "trajectory.txt").write_text(
            "\n".join(rollout.trajectory) + "\n", encoding="utf-8"
        )
        write_json(
            folder / "meta.json",
            {
                "label": label,
                "note": note,
                "ok": rollout.ok,
                "error": rollout.error,
                "gaps": rollout.gaps,
                "harness_fingerprint": harness.fingerprint(),
            },
        )
        return Probe(label, harness, rollout, note)

    def propose(self, start: Probe, dim: str, index: int) -> tuple[Harness, str]:
        self.budget.proposals += 1
        prop = self.proposer.propose(self.task, start.harness, [start.rollout], dim, index)
        return prop.harness, prop.note

    def compose(self, a: Probe, b: Probe, base: Harness) -> tuple[Harness, str]:
        self.budget.proposals += 1
        return compose(a.harness, b.harness, base), f"compose {a.label} + {b.label}"

    def run(self, start: Harness, mode: str) -> dict[str, Any]:
        if mode not in MODES:
            raise ValueError(f"unknown mode {mode!r}; choose parallel or sequential")
        base = self.probe("base", start, "starting harness")
        probes = [base]
        rounds = []
        if mode == "parallel":
            invs, doms = [], []
            for j in range(self.k):
                h, note = self.propose(base, INV, j)
                invs.append(self.probe(f"inv{j + 1}", h, note))
                h, note = self.propose(base, DOM, j)
                doms.append(self.probe(f"dom{j + 1}", h, note))
            comps = []
            for j in range(self.k):
                h, note = self.compose(invs[j], doms[j], start)
                comps.append(self.probe(f"comp{j + 1}", h, note))
            probes += invs + doms + comps
            selection = blind_select(probes, self.seed)
        else:
            current = base
            for step in range(self.k):
                h, note = self.propose(current, INV, step)
                inv = self.probe(f"s{step + 1}-inv", h, note)
                h, note = self.propose(current, DOM, step)
                dom = self.probe(f"s{step + 1}-dom", h, note)
                h, note = self.compose(inv, dom, current.harness)
                comp = self.probe(f"s{step + 1}-comp", h, note)
                probes += [inv, dom, comp]
                pick = blind_select([current, inv, dom, comp], self.seed + step)
                current = next(p for p in probes if p.label == pick["id_map"][pick["chosen_id"]])
                rounds.append({"step": step + 1, "kept": current.label, "why": pick["why"]})
            selection = blind_select([current], self.seed)
            selection["why"] = f"result of {self.k} sequential rounds"
        chosen = next(p for p in probes if p.label == selection["id_map"][selection["chosen_id"]])
        edits = added_lines(start, chosen.harness)
        return {
            "mode": mode,
            "k": self.k,
            "probes": [
                {"label": p.label, "note": p.note, "ok": p.rollout.ok, "gaps": p.rollout.gaps}
                for p in probes
            ],
            "rounds": rounds,
            "selection": {
                "chosen_label": chosen.label,
                "chosen_id": selection["chosen_id"],
                "id_map": selection["id_map"],
                "why": selection["why"],
            },
            "chosen_harness": chosen.harness,
            "base_gaps": base.rollout.gaps,
            "final_gaps": chosen.rollout.gaps,
            "lessons": [
                {"component": e["component"], "lesson": e["line"], "task": self.task.id}
                for e in edits
            ],
            "budget": self.budget.as_dict(),
        }
