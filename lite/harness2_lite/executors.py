"""Executors run one task under one harness and return a rollout.

* ``mock``: a deterministic, offline tool-loop agent. Its behaviour depends on
  what the harness tells it, and it logs ``[GAP:<code>]`` lines in its
  trajectory when it notices it cut a corner. That gives the improvement loop
  a real signal without any model keys.
* ``opencode`` / ``codex``: real coding agents, run headless. The harness is
  written to ``AGENTS.md`` in the work folder, which both tools read.
* ``command``: any program, from a template such as ``"mytool {prompt_file}"``.
"""

from __future__ import annotations

import csv
import io
import re
import shlex
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from harness2_lite.harness import Harness
from harness2_lite.tasks import Task

# Phrase in the harness -> behaviour of the mock agent.
TRIGGERS = {
    "read_all": "read every input file",
    "calc": "show calculations",
    "checklist": "address each listed requirement",
    "risk": "flag risks",
    "cite": "cite the source file",
    "save": "save the deliverable",
}
GAP_ORDER = ("read_all", "calc", "checklist", "risk", "cite", "save")
RISK_WORDS = (
    "risk",
    "deadline",
    "overdue",
    "penalty",
    "liability",
    "expire",
    "retaliation",
    "auto-renew",
    "stale",
)
STOPWORDS = {"the", "and", "for", "any", "each", "this", "with", "that", "from"}
GAP_RE = re.compile(r"\[GAP:([a-z_]+)\]")


@dataclass
class Rollout:
    output: str
    trajectory: list[str]
    workdir: Path
    gaps: list[str] = field(default_factory=list)
    ok: bool = True
    error: str = ""


class Executor:
    name = "base"

    def available(self) -> tuple[bool, str]:
        return True, "built in"

    def run(self, task: Task, harness: Harness, workdir: Path) -> Rollout:
        raise NotImplementedError


def _words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 2} - STOPWORDS


def _numeric_totals(text: str) -> dict[str, float]:
    rows = list(csv.DictReader(io.StringIO(text)))
    totals: dict[str, float] = {}
    if not rows:
        return totals
    for col in rows[0]:
        try:
            totals[col] = sum(float(str(r[col]).replace(",", "")) for r in rows)
        except (TypeError, ValueError):
            continue
    return totals


class MockExecutor(Executor):
    name = "mock"

    def run(self, task: Task, harness: Harness, workdir: Path) -> Rollout:
        workdir.mkdir(parents=True, exist_ok=True)
        h = harness.text().lower()
        on = {code: phrase in h for code, phrase in TRIGGERS.items()}
        traj: list[str] = [f"task {task.id}: start"]
        out: list[str] = [f"# {task.title}", ""]

        files = sorted(task.files)
        read = files if on["read_all"] else files[:1]
        for name in read:
            traj.append(f"tool read_file {name}")
        if len(read) < len(files):
            skipped = ", ".join(files[len(read) :])
            traj.append(f"[GAP:read_all] stopped after {read[0]}; did not open {skipped}")
        lines = [(n, ln.strip()) for n in read for ln in task.files[n].splitlines() if ln.strip()]

        out.append("## Inputs")
        for name in read:
            first = next((ln.strip() for ln in task.files[name].splitlines() if ln.strip()), "")
            out.append(f"- {name}: {first}")

        total_lines: list[str] = []
        for name in read:
            if not name.endswith(".csv"):
                continue
            totals = _numeric_totals(task.files[name])
            if on["calc"]:
                traj.append(f"tool python sum columns of {name}")
                out.append("")
                new = [f"Total {col} in {name}: {v:.2f}" for col, v in totals.items()]
                total_lines += new
                out += new
            elif totals:
                traj.append(f"[GAP:calc] described {name} without computing any totals")

        reqs = [ln[2:].strip() for ln in task.prompt.splitlines() if ln.startswith("- ")]
        if reqs:
            if on["checklist"]:
                out += ["", "## Requirements"]
                for req in reqs:
                    want = _words(req)
                    pool = lines + [("calc", t) for t in total_lines]
                    best = max(pool, key=lambda x: len(want & _words(x[1])), default=None)
                    hit = (
                        best[1]
                        if best and len(want & _words(best[1])) >= 2
                        else "not found in the files read"
                    )
                    out.append(f"- [x] {req}: {hit}")
            else:
                traj.append(
                    f"[GAP:checklist] answered in prose; {len(reqs)} requirements not checked off"
                )

        if "risk" in task.prompt.lower():
            if on["risk"]:
                found = [ln for _, ln in lines if any(w in ln.lower() for w in RISK_WORDS)]
                out += ["", "## Risks"] + [f"- {ln}" for ln in found or ["none found in inputs"]]
            else:
                traj.append("[GAP:risk] the task asked about risks; no risk review was done")

        if files:
            if on["cite"]:
                out += ["", "Sources: " + ", ".join(read)]
            else:
                traj.append("[GAP:cite] facts given without naming their source files")

        answer = "\n".join(out).strip() + "\n"
        if task.deliverable:
            if on["save"]:
                (workdir / task.deliverable).write_text(answer, encoding="utf-8")
                traj.append(f"tool write_file {task.deliverable}")
            else:
                traj.append(f"[GAP:save] printed the answer; {task.deliverable} was not written")
        traj.append("done")
        gaps = [g for g in GAP_RE.findall("\n".join(traj))]
        return Rollout(answer, traj, workdir, gaps)


PROMPT_SUFFIX = (
    "\n\nInput files are in ./inputs. Write any deliverable into the current folder. "
    "Follow the rules in AGENTS.md."
)


class CommandExecutor(Executor):
    """Run an external agent CLI headless inside a prepared work folder."""

    def __init__(self, name: str, template: list[str], timeout: float = 900.0) -> None:
        self.name = name
        self.template = template
        self.timeout = timeout

    def available(self) -> tuple[bool, str]:
        exe = shutil.which(self.template[0])
        return (exe is not None, exe or f"`{self.template[0]}` not found on PATH")

    def run(self, task: Task, harness: Harness, workdir: Path) -> Rollout:
        workdir.mkdir(parents=True, exist_ok=True)
        inputs = workdir / "inputs"
        inputs.mkdir(exist_ok=True)
        for name, text in task.files.items():
            (inputs / name).write_text(text, encoding="utf-8")
        (workdir / "AGENTS.md").write_text(harness.render(), encoding="utf-8")
        prompt = task.prompt + PROMPT_SUFFIX
        prompt_file = workdir / "PROMPT.md"
        prompt_file.write_text(prompt, encoding="utf-8")
        last = workdir / ".last_message.txt"
        values = {
            "prompt": prompt,
            "prompt_file": str(prompt_file),
            "workdir": str(workdir),
            "last_message": str(last),
        }
        argv = [part.format(**values) for part in self.template]
        try:
            proc = subprocess.run(
                argv,
                check=False,
                cwd=workdir,
                capture_output=True,
                text=True,
                timeout=self.timeout,
                stdin=subprocess.DEVNULL,
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            return Rollout("", [f"error: {exc}"], workdir, [], ok=False, error=str(exc))
        output = last.read_text(encoding="utf-8") if last.exists() else proc.stdout
        traj = (proc.stdout + "\n" + proc.stderr).splitlines()
        ok = proc.returncode == 0
        err = "" if ok else f"exit code {proc.returncode}: {proc.stderr.strip()[-300:]}"
        return Rollout(output, traj, workdir, GAP_RE.findall(proc.stdout + proc.stderr), ok, err)


# Headless invocations, from each tool's docs:
#   OpenCode: `opencode run "<prompt>"`            https://opencode.ai/docs/cli/
#   Codex:    `codex exec ... "<prompt>"`, with `--sandbox workspace-write` to let it write,
#             `--skip-git-repo-check` outside a git repo, `-o` to save the final message.
#             https://developers.openai.com/codex/noninteractive
OPENCODE = ["opencode", "run", "{prompt}"]
CODEX = [
    "codex",
    "exec",
    "--skip-git-repo-check",
    "--sandbox",
    "workspace-write",
    "-o",
    "{last_message}",
    "{prompt}",
]
EXECUTORS = ("mock", "opencode", "codex", "command")


def make_executor(name: str, command: str | None = None, timeout: float = 900.0) -> Executor:
    if name == "mock":
        return MockExecutor()
    if name == "opencode":
        return CommandExecutor("opencode", OPENCODE, timeout)
    if name == "codex":
        return CommandExecutor("codex", CODEX, timeout)
    if name == "command":
        if not command:
            raise ValueError("--executor command needs --command, e.g. 'mytool {prompt_file}'")
        return CommandExecutor("command", shlex.split(command), timeout)
    raise ValueError(f"unknown executor {name!r}; choose from {', '.join(EXECUTORS)}")
