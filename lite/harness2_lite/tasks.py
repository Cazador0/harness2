"""Tasks: a prompt, its input files, an optional deliverable and a hidden rubric."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

CRITERION_KINDS = {"contains", "regex", "file_exists", "number", "min_words", "llm"}


@dataclass(frozen=True)
class Task:
    id: str
    domain: str
    title: str
    prompt: str
    files: dict[str, str] = field(default_factory=dict)
    deliverable: str | None = None
    rubric: list[dict[str, Any]] = field(default_factory=list)
    family: str = ""

    def __post_init__(self) -> None:
        if not self.id or not self.domain or not self.prompt:
            raise ValueError(f"task needs id, domain and prompt: {self.id!r}")
        for crit in self.rubric:
            if crit.get("kind") not in CRITERION_KINDS:
                raise ValueError(f"task {self.id}: unknown criterion kind {crit.get('kind')!r}")

    def public(self) -> dict[str, Any]:
        """What the agent and the improver may see. The rubric is never included."""
        data = asdict(self)
        data.pop("rubric")
        return data

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Task:
        return cls(
            id=str(data["id"]),
            domain=str(data["domain"]),
            title=str(data.get("title") or data["id"]),
            prompt=str(data["prompt"]),
            files=dict(data.get("files") or {}),
            deliverable=data.get("deliverable"),
            rubric=list(data.get("rubric") or []),
            family=str(data.get("family", "")),
        )


def load_tasks(path: Path) -> list[Task]:
    if not path.exists():
        raise FileNotFoundError(f"no tasks at {path}; run `h2 setup` first")
    raw = json.loads(path.read_text(encoding="utf-8"))
    tasks = [Task.from_dict(t) for t in raw["tasks"]]
    ids = [t.id for t in tasks]
    if len(ids) != len(set(ids)):
        raise ValueError(f"duplicate task ids in {path}")
    return tasks
