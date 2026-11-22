# harness2/

The Python release: the adaptation method, the three benchmark adapters, the two agent substrates and the console scripts.

| File | Purpose |
|---|---|
| `__init__.py` | Package root. |
| `config.py` | Deployment settings, model IDs and dependency pins; shell values override the local settings file. |
| `demo.py` | Deterministic two-task adapter and proposer for running the real workflow without a model. |
| `install.py` | Clones pinned dependencies, applies `third_party/patches/`, copies runner overlays. |
| `preflight.py` | Readiness checks run before any rollout is spent. |
| `core/` | Benchmark- and substrate-independent method code. |
| `benchmarks/` | One adapter per benchmark. |
| `substrate/` | OpenCode and Codex solver substrates. |
| `cli/` | Console scripts declared in `pyproject.toml`. |

Used by: The console scripts in `pyproject.toml` ([project.scripts]) are the entry points. `tests/` imports the package directly; `experiment/scripts/` shells out to it.
