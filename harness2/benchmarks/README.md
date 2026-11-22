# harness2/benchmarks/

One adapter per benchmark. Each implements `BenchmarkAdapter` from `harness2/core/spec.py`.

| File | Purpose |
|---|---|
| `__init__.py` | Package docstring. |
| `jobbench.py` | JobBench adapter (`--bench jb`). |
| `jb_opencode_runner.py` | Per-rollout JobBench OpenCode launcher, run as a subprocess. |
| `lab.py` | LAB (harvey-labs) adapter (`--bench lab`). |
| `workbuddy.py` | WorkBuddy-Bench adapter (`--bench wb`), one (subset, substrate) cell per instance. |
| `wb_render.py` | Renders WB deliverables to text for the selector and judge. |
| `tasks.py` | Task discovery and optional split files. |
| `golden_pr.py` | Golden PR Replay adapter for private repositories; only tests import it today. |

Used by: `harness2/cli/_common.py` builds the adapters from `--bench`; `harness2/core/schedule.py` drives them. `scripts/split_tasks.py` uses `tasks.py`.
