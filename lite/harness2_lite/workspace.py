"""The workspace folder: config, starting harness, benchmark tasks and runs.

h2-work/
  h2.json                     defaults for `h2 run`
  harness/<component>.md      the starting harness you edit by hand
  benchmarks/<name>/tasks.json
  runs/<name>/<run>/          one folder per run configuration
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from harness2_lite.harness import Harness
from harness2_lite.util import read_json, write_json

DEFAULTS: dict[str, Any] = {
    "executor": "mock",
    "mode": "parallel",
    "k": 2,
    "seed": 0,
    "proposer": "heuristic",
    "carry": True,
    "timeout": 900,
}


class Workspace:
    def __init__(self, root: Path) -> None:
        self.root = root

    @property
    def config_path(self) -> Path:
        return self.root / "h2.json"

    @property
    def harness_dir(self) -> Path:
        return self.root / "harness"

    def bench_dir(self, name: str) -> Path:
        return self.root / "benchmarks" / name

    def tasks_path(self, name: str) -> Path:
        return self.bench_dir(name) / "tasks.json"

    def runs_dir(self, name: str | None = None) -> Path:
        return self.root / "runs" / name if name else self.root / "runs"

    def exists(self) -> bool:
        return self.config_path.exists()

    def init(self) -> bool:
        """Create the workspace. Returns False if it already existed (nothing overwritten)."""
        if self.exists():
            return False
        self.root.mkdir(parents=True, exist_ok=True)
        write_json(self.config_path, DEFAULTS)
        if not self.harness_dir.exists():
            Harness.default().save(self.harness_dir)
        return True

    def config(self) -> dict[str, Any]:
        return {**DEFAULTS, **(read_json(self.config_path, {}) or {})}

    def harness(self) -> Harness:
        return Harness.load(self.harness_dir)
