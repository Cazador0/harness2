"""Score a finished rollout against its task's rubric.

Criterion kinds (each may carry a ``weight``, default 1):

* ``contains``    all ``terms`` appear (case-insensitive); ``any: true`` for any one
* ``regex``       ``pattern`` matches
* ``file_exists`` the agent wrote ``path`` (non-empty) in its work folder
* ``number``      a number after ``label`` is within ``tol`` of ``value``
* ``min_words``   the answer has at least ``n`` words
* ``llm``         a model answers PASS/FAIL for ``rubric`` text; skipped when no
                  model is configured (see ``harness2_lite.llm``)

Score = passed weight / judged weight. ``all_pass`` is true when every judged
criterion passed (the LAB-style strict metric).
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from harness2_lite.llm import LLMClient
from harness2_lite.tasks import Task

SKIP_FILES = {"AGENTS.md", "PROMPT.md", ".last_message.txt"}
JUDGE_SYSTEM = (
    "You grade an AI agent's work against one rubric item. Reply with JSON only: "
    '{"verdict": "PASS" or "FAIL", "reason": "<one sentence>"}'
)


def gather_text(output: str, workdir: Path) -> str:
    parts = [output]
    if workdir.is_dir():
        for path in sorted(workdir.rglob("*")):
            if path.is_file() and path.name not in SKIP_FILES and "inputs" not in path.parts:
                try:
                    parts.append(path.read_text(encoding="utf-8"))
                except (UnicodeDecodeError, OSError):
                    continue
    return "\n".join(parts)


def check(
    crit: dict[str, Any], text: str, workdir: Path, task: Task, llm: LLMClient | None
) -> tuple[bool | None, str]:
    kind = crit["kind"]
    low = text.lower()
    if kind == "contains":
        terms = [str(t) for t in crit["terms"]]
        hits = [t for t in terms if t.lower() in low]
        ok = bool(hits) if crit.get("any") else len(hits) == len(terms)
        missing = [t for t in terms if t not in hits]
        return ok, "found" if ok else f"missing: {', '.join(missing)}"
    if kind == "regex":
        ok = re.search(crit["pattern"], text, re.IGNORECASE | re.MULTILINE) is not None
        return ok, "matched" if ok else f"no match for {crit['pattern']!r}"
    if kind == "file_exists":
        path = workdir / crit["path"]
        ok = path.is_file() and path.stat().st_size > 0
        return ok, "written" if ok else f"{crit['path']} not written"
    if kind == "number":
        pattern = re.escape(crit["label"]) + r"[^\d\n-]*(-?[\d,]*\.?\d+)"
        tol = float(crit.get("tol", 0.01))
        for match in re.finditer(pattern, text, re.IGNORECASE):
            value = float(match.group(1).replace(",", ""))
            if abs(value - float(crit["value"])) <= tol:
                return True, f"{crit['label']} = {value:g}"
        return False, f"no '{crit['label']}' near {crit['value']}"
    if kind == "min_words":
        n = len(text.split())
        return n >= int(crit["n"]), f"{n} words"
    if kind == "llm":
        if llm is None:
            return None, "skipped: no judge model configured"
        reply = llm.chat_json(
            JUDGE_SYSTEM,
            f"TASK:\n{task.prompt}\n\nRUBRIC ITEM:\n{crit['rubric']}\n\nAGENT WORK:\n{text[-12000:]}",
        )
        verdict = str(reply.get("verdict", "")).upper()
        return verdict == "PASS", str(reply.get("reason", ""))
    raise ValueError(f"unknown criterion kind {kind!r}")


def score(task: Task, output: str, workdir: Path, llm: LLMClient | None = None) -> dict[str, Any]:
    text = gather_text(output, workdir)
    results = []
    got = total = 0.0
    for crit in task.rubric:
        ok, detail = check(crit, text, workdir, task, llm)
        weight = float(crit.get("weight", 1))
        if ok is not None:
            total += weight
            got += weight if ok else 0
        results.append({"kind": crit["kind"], "weight": weight, "passed": ok, "detail": detail})
    judged = [r for r in results if r["passed"] is not None]
    return {
        "score": round(got / total, 4) if total else None,
        "all_pass": bool(judged) and all(r["passed"] for r in judged),
        "skipped": len(results) - len(judged),
        "criteria": results,
    }
