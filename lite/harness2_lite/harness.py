"""The harness: everything around the model that we can test and improve."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from harness2_lite.util import stable_hash

COMPONENTS = (
    "system_prompt",
    "guardrails",
    "memory",
    "tools",
    "subagents",
    "skills",
    "scripts",
    "plugins",
)

DEFAULT_PARTS = {
    "system_prompt": (
        "You are a careful agent working inside a tool loop. Use the available tools "
        "to complete the task and reply with a concise answer."
    ),
    "guardrails": "Do not invent facts that are not in the task files.",
    "memory": "",
    "tools": (
        "read_file(path): read one task file.\n"
        "write_file(path, text): write a deliverable into the work folder."
    ),
    "subagents": "",
    "skills": "",
    "scripts": "",
    "plugins": "",
}


@dataclass(frozen=True)
class Harness:
    parts: dict[str, str] = field(default_factory=lambda: dict(DEFAULT_PARTS))

    def __post_init__(self) -> None:
        unknown = set(self.parts) - set(COMPONENTS)
        if unknown:
            raise ValueError(f"unknown harness components: {sorted(unknown)}")

    @classmethod
    def default(cls) -> Harness:
        return cls(dict(DEFAULT_PARTS))

    @classmethod
    def load(cls, folder: Path) -> Harness:
        if not folder.is_dir():
            raise FileNotFoundError(f"harness folder not found: {folder}")
        parts = {}
        for name in COMPONENTS:
            path = folder / f"{name}.md"
            parts[name] = path.read_text(encoding="utf-8").strip() if path.exists() else ""
        return cls(parts)

    def save(self, folder: Path) -> None:
        folder.mkdir(parents=True, exist_ok=True)
        for name in COMPONENTS:
            (folder / f"{name}.md").write_text(self.get(name) + "\n", encoding="utf-8")

    def get(self, name: str) -> str:
        return self.parts.get(name, "")

    def fingerprint(self) -> str:
        return stable_hash({n: self.get(n) for n in COMPONENTS})

    def text(self) -> str:
        return "\n".join(self.get(n) for n in COMPONENTS)

    def size(self) -> int:
        return len(self.text())

    def with_line(self, component: str, line: str) -> Harness:
        """Return a copy with one line appended to a component (no duplicates)."""
        if component not in COMPONENTS:
            raise ValueError(f"unknown component: {component}")
        current = self.get(component)
        if line.strip() in current.splitlines():
            return self
        parts = dict(self.parts)
        parts[component] = (current + "\n" + line).strip() if current else line
        return Harness(parts)

    def render(self) -> str:
        """Markdown for AGENTS.md, which OpenCode and Codex both read."""
        out = ["# Agent harness", ""]
        for name in COMPONENTS:
            body = self.get(name)
            if body:
                out += [f"## {name.replace('_', ' ').title()}", "", body, ""]
        return "\n".join(out)


def added_lines(start: Harness, end: Harness) -> list[dict[str, str]]:
    """Lines present in ``end`` but not in ``start``, per component."""
    edits = []
    for name in COMPONENTS:
        before = set(start.get(name).splitlines())
        for line in end.get(name).splitlines():
            if line and line not in before:
                edits.append({"component": name, "line": line})
    return edits


def compose(a: Harness, b: Harness, base: Harness) -> Harness:
    """Merge the edits that ``a`` and ``b`` each made on top of ``base``."""
    out = a
    for edit in added_lines(base, b):
        out = out.with_line(edit["component"], edit["line"])
    return out
