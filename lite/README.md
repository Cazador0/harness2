# Harness2 lite (`h2`)

A small command line app for testing and improving an AI agent's **harness**: the
system prompt, guardrails, memory, tools, subagents, skills, scripts and plugins
around a fixed model. It runs benchmark tasks, refines the harness on each task,
judges the results against hidden rubrics, writes a report, and resumes where it
stopped.

It has no dependencies beyond Python 3.11+, and the default setup needs no model
keys: an offline mock agent stands in for a real one so you can try the whole
loop in a few seconds. It lives beside the full research framework in this repo
(`../harness2`) and shares its ideas, not its code.

## Install

```bash
cd lite
python -m venv .venv && source .venv/bin/activate   # or: uv venv && source .venv/bin/activate
pip install -e .                                     # or: uv pip install -e .
h2 --help
```

For development, install the test tools too: `pip install -e '.[dev]'`, then `pytest`.

## Try it in one command

```bash
h2 demo
```

This sets up two small bookkeeping tasks in `./h2-work`, checks they are ready,
runs them with parallel and then sequential refinement (k=2), judges both runs
and prints a report:

```
| Run                   | Benchmark | Mode       | k | Tasks done | Base score | Final score | Change  |
|-----------------------|-----------|------------|---|------------|------------|-------------|---------|
| mock-parallel-k2-s0   | demo      | parallel   | 2 | 2/2        | 25%        | 58%         | +33 pts |
| mock-sequential-k2-s0 | demo      | sequential | 2 | 2/2        | 42%        | 83%         | +42 pts |
```

Try the other task sets the same way: `h2 demo --benchmark jobbench`, `lab` or
`workbuddy`. Run `h2 demo` again and finished tasks are skipped, not redone.

## The workflow, step by step

```bash
h2 benchmarks                                # list task sets
h2 init                                      # create ./h2-work (use -w PATH for another folder)
h2 setup jobbench                            # load tasks (bundled samples by default)
h2 check jobbench                            # is everything ready? exit code 1 if not
h2 run jobbench --mode parallel --k 2        # refine the harness on each task
h2 run jobbench --mode sequential --k 3      # a second run, kept in its own folder
h2 judge h2-work/runs/jobbench/mock-parallel-k2-s0
h2 report h2-work/runs/jobbench/mock-parallel-k2-s0 h2-work/runs/jobbench/mock-sequential-k3-s0
h2 status                                    # tasks and runs in the workspace
```

Useful `run` options: `--tasks id1,id2`, `--domain NAME`, `--limit N`, `--seed`,
`--no-carry`, `--tag NAME` (a separate run with otherwise equal settings) and
`--fresh` (delete this run's results and start over). Defaults come from
`h2-work/h2.json`.

## Task sets

| Name | Work | Bundled offline samples | Real data |
|---|---|---|---|
| `demo` | bookkeeping | 2 tasks | none |
| `jobbench` | job work by occupation | HR onboarding plan, budget variance memo | [JobBench dataset](https://huggingface.co/datasets/JobBench/job-bench), [eval code](https://github.com/Job-Bench/job-bench-eval) |
| `lab` | legal work by practice area | NDA review, termination risk memo | [Harvey LAB](https://github.com/harveyai/harvey-labs) |
| `workbuddy` | office, web and code | sales summary, signup page audit, bug fix plan | [WorkBuddy-Bench](https://github.com/Tencent/workbuddy-bench) |

The bundled samples are written for this tool and are **not** items from the
upstream benchmarks. To use real tasks, download the data yourself (check each
project's license; WorkBuddy-Bench has its own terms) and import it:

```bash
h2 setup jobbench --source ~/data/job-bench
h2 setup lab --source ~/src/harvey-labs
h2 setup workbuddy --source ~/src/workbuddy-bench
```

The importers read the documented layouts and accept small differences in file
names:

* JobBench: `dataset/<occupation>/<task>/` with a prompt file, `reference_files/`
  and a rubric JSON shaped like `{"rubrics": [{"rubric": "...", "weight": 1}]}`.
  Each rubric item becomes an LLM-judged criterion.
* LAB: `tasks/<practice-area>/<task>/task.json` with the instructions and a rubric
  or criteria list, also LLM-judged. Upstream LAB documents need Pandoc and
  Poppler, which `h2 check` looks for.
* WorkBuddy-Bench: `<subset>/<task>/task.toml` plus `instruction.md`. Upstream
  scoring runs in Docker with their verifier, so imported tasks have no local
  rubric; `h2 check` looks for `docker`.

Real-data importing is tested against fixture folders shaped like those layouts,
not against the full downloads, so expect to adjust it on first use.

## Agents (executors)

| `--executor` | What runs | Needs |
|---|---|---|
| `mock` (default) | a deterministic offline tool-loop agent | nothing |
| `opencode` | `opencode run "<prompt>"` ([docs](https://opencode.ai/docs/cli/)) | `opencode` on PATH, signed in |
| `codex` | `codex exec --skip-git-repo-check --sandbox workspace-write -o <file> "<prompt>"` ([docs](https://developers.openai.com/codex/noninteractive)) | `codex` on PATH, signed in |
| `command` | your own template, e.g. `--command "mytool {prompt_file}"` | that tool |

For real agents, each rollout gets its own work folder with the task files in
`inputs/` and the harness written to `AGENTS.md`, which OpenCode and Codex both
read. Template placeholders: `{prompt}`, `{prompt_file}`, `{workdir}`,
`{last_message}`. Set `--timeout` for slow agents.

The mock agent follows rules it finds in the harness (for example "read every
input file" or "save the deliverable") and logs a `[GAP:...]` line in its
trajectory each time it cuts a corner. That is the signal the offline improver
uses, so the demo shows real improvement without peeking at rubrics.

## How refinement works

**Task-level recursion (Propose, Probe, Compose).** Edits come in two kinds:
INV (a rule for any task, in guardrails, system prompt or tools) and DOM (a skill
for this task's domain).

* `--mode parallel`: k INV and k DOM edits all start from the base harness, then
  each INV/DOM pair is composed.
* `--mode sequential`: k rounds; each round makes one INV and one DOM edit on the
  current best harness, composes them, and keeps the best of the four.

Both modes cost the same per task: **R = 1 + 3k** agent runs and **P = 3k**
improver calls, which the report lists so modes can be compared fairly.

**Blind selection.** The harness to keep is chosen from anonymous ids and
trajectory signals (open gaps, errors, harness size). Selection never sees
labels, rubrics or scores, and the improver never sees the rubric.

**Harnessing-level recursion.** With carry on (default), the harness adopted on
one task becomes the starting harness for the next task in the same domain, and
its lessons are stored in the run's `library/<domain>.json`.

**Improvers.** `--proposer heuristic` (default, offline) turns each logged gap
into one rule. `--proposer llm` asks any OpenAI-compatible model:

```bash
export H2_LLM_BASE_URL=https://api.openai.com/v1   # or a local server
export H2_LLM_MODEL=<model name>
export H2_LLM_API_KEY=...                          # if the server needs one
h2 run lab --proposer llm --executor codex
```

The same settings turn on `llm` rubric items in `h2 judge`; without them those
items are skipped and the report says how many.

## Judging

`h2 judge` scores the base run and the kept run of each task, only after
selection. Rubric items can be `contains`, `regex`, `file_exists`, `number`
(a value next to a label, within a tolerance), `min_words` and `llm`, each with a
weight. Each task gets a partial score (passed weight over judged weight) and an
all-pass flag, like LAB's two metrics.

## Results and resume

```
h2-work/
  h2.json                        defaults
  harness/<component>.md         the starting harness; edit these by hand
  benchmarks/<name>/tasks.json
  runs/<name>/<executor>-<mode>-k<k>-s<seed>[-tag]/
    run.json                     the run's settings
    start_harness/
    library/<domain>.json        adopted harness and lessons
    tasks/<task>/summary.json    status, selection, budget, lessons
    tasks/<task>/judgement.json  rubric results for base and final
    tasks/<task>/rollouts/<label>/{output.md,trajectory.txt,harness/,work/}
    report.md, report.json
```

Running the same `h2 run` command again skips finished tasks and redoes
unfinished or failed ones. If the settings, the starting harness or the task list
changed, `h2 run` refuses to mix results and asks for `--tag` or `--fresh`.

## Tests

```bash
pip install -e '.[dev]'
pytest
ruff check harness2_lite tests
```
