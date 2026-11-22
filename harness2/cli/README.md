# harness2/cli/

Console scripts. Each module's docstring is its `--help` text.

| File | Purpose |
|---|---|
| `__init__.py` | Package docstring. |
| `_common.py` | Shared adapter construction and on-disk conventions. |
| `run_sweep.py` | `harness2`: one adaptation sweep. |
| `judge.py` | `harness2-judge`: score the selected runs of a namespace. |
| `report.py` | `harness2-report`: read-only score report from judged.json. |
| `check.py` | `harness2-check`: readiness checks for one benchmark. |
| `setup.py` | `harness2-setup`: install one benchmark's tools and data. |
| `demo.py` | `harness2-demo`: the local deterministic workflow. |
| `bridge.py` | `harness2-bridge`: Responses-API endpoint on Vertex AI for the Codex executor. |

Used by: Users and `scripts/run_*.sh` call these through the entry points in `pyproject.toml`. `scripts/check_setup.py` and `scripts/setup_benchmark.py` forward to `check` and `setup`.
