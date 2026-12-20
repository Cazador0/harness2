"""Proposers edit a harness after reading what happened in a rollout.

They see the task text, the harness and the trajectory. They never see the
rubric or any score.

Two edit dimensions, as in the original Harness2 design:
* INV: an invariant rule that should hold for any task (guardrails, system prompt, tools).
* DOM: a domain-specific skill that applies to this task's domain only.
"""

from __future__ import annotations

from dataclasses import dataclass

from harness2_lite.executors import GAP_ORDER, Rollout
from harness2_lite.harness import COMPONENTS, Harness
from harness2_lite.llm import LLMClient
from harness2_lite.tasks import Task

INV, DOM = "INV", "DOM"

# gap code -> (component for INV rule, rule text). Each rule contains the phrase
# the mock agent listens for, so a fix that is adopted actually changes behaviour.
INV_RULES = {
    "read_all": ("guardrails", "Always read every input file before answering."),
    "calc": (
        "system_prompt",
        "When inputs include tables, show calculations with explicit totals.",
    ),
    "checklist": ("system_prompt", "Address each listed requirement on its own line."),
    "risk": ("guardrails", "Flag risks found in the inputs under a Risks heading."),
    "cite": ("guardrails", "Cite the source file for every fact you use."),
    "save": (
        "tools",
        "Save the deliverable to the requested path with write_file before replying.",
    ),
}
DOM_TEXT = {
    "read_all": "read every input file; facts in these tasks are split across files",
    "calc": "show calculations for every table so totals can be checked",
    "checklist": "address each listed requirement explicitly, in order",
    "risk": "flag risks and deadlines the reader must act on",
    "cite": "cite the source file next to each figure",
    "save": "save the deliverable file; the reviewer opens the file, not the chat",
}


@dataclass(frozen=True)
class Proposal:
    harness: Harness
    note: str


class Proposer:
    name = "base"

    def propose(
        self, task: Task, harness: Harness, rollouts: list[Rollout], dim: str, index: int
    ) -> Proposal:
        raise NotImplementedError


def open_gaps(rollouts: list[Rollout]) -> list[str]:
    seen = {g for r in rollouts for g in r.gaps}
    known = [g for g in GAP_ORDER if g in seen]
    return known + sorted(seen - set(known))


class HeuristicProposer(Proposer):
    """Offline proposer: turns each logged gap into one harness rule."""

    name = "heuristic"

    def propose(self, task, harness, rollouts, dim, index):
        gaps = [g for g in open_gaps(rollouts) if g in INV_RULES]
        if not gaps:
            return Proposal(harness, "no gaps in the trajectory; harness kept as is")
        # INV and DOM start at different gaps so a composition covers two fixes.
        gap = gaps[(index + (1 if dim == DOM else 0)) % len(gaps)]
        if dim == INV:
            component, line = INV_RULES[gap]
        else:
            component, line = "skills", f"{task.domain}: {DOM_TEXT[gap]}."
        return Proposal(
            harness.with_line(component, line), f"{dim} fix for gap '{gap}' in {component}"
        )


SYSTEM = (
    "You improve the harness of an AI agent: its system prompt, guardrails, memory, tools, "
    "subagents, skills, scripts and plugins. You will see a task, the current harness and the "
    "agent's trajectory. Propose ONE small edit that would make the agent do the task better. "
    'Reply with JSON only: {"component": "<one of: ' + ", ".join(COMPONENTS) + '>", '
    '"line": "<one line to append>", "note": "<why>"}'
)


class LLMProposer(Proposer):
    """Asks an OpenAI-compatible model for the edit."""

    name = "llm"

    def __init__(self, client: LLMClient) -> None:
        self.client = client

    def propose(self, task, harness, rollouts, dim, index):
        scope = (
            "Write an invariant rule that should hold for ANY task (prefer guardrails, "
            "system_prompt or tools)."
            if dim == INV
            else f"Write a skill specific to the '{task.domain}' domain (prefer skills or memory)."
        )
        traj = "\n".join(line for r in rollouts for line in r.trajectory[-60:])
        user = (
            f"Edit dimension: {dim}. {scope}\nCandidate number {index}; make it differ from "
            f"other candidates.\n\nTASK ({task.domain}):\n{task.prompt}\n\nHARNESS:\n"
            f"{harness.render()}\n\nTRAJECTORY:\n{traj}\n\nAGENT ANSWER:\n"
            f"{rollouts[-1].output[-3000:] if rollouts else ''}"
        )
        reply = self.client.chat_json(SYSTEM, user)
        component = str(reply.get("component", "")).strip()
        line = " ".join(str(reply.get("line", "")).split())
        if component not in COMPONENTS or not line:
            raise ValueError(f"LLM proposer returned an unusable edit: {reply!r}")
        note = str(reply.get("note", "")).strip() or f"{dim} edit in {component}"
        return Proposal(harness.with_line(component, line), note)


def make_proposer(name: str) -> Proposer:
    if name == "heuristic":
        return HeuristicProposer()
    if name == "llm":
        client = LLMClient.from_env()
        if client is None:
            raise ValueError("--proposer llm needs H2_LLM_BASE_URL and H2_LLM_MODEL set")
        return LLMProposer(client)
    raise ValueError(f"unknown proposer {name!r}; choose heuristic or llm")
