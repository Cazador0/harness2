# scripts/

Shell and Python entry points around the console scripts.

| File | Purpose |
|---|---|
| `run_jobbench.sh` | End-to-end JobBench: check, adapt, judge, report. |
| `run_lab.sh` | End-to-end LAB run. |
| `run_workbuddy.sh` | End-to-end WorkBuddy-Bench run. |
| `check_provenance.py` | Verifies third_party files against dependencies/ASSETS.json. |
| `check_setup.py` | Compatibility wrapper for `harness2-check`. |
| `setup_benchmark.py` | Compatibility wrapper for `harness2-setup`. |
| `split_tasks.py` | Writes an optional stratified train/test split. |
| `render_readme_typing.py` | Generates assets/harness2-setup.gif (needs Pillow). |
| `agent-cli.sh` | Front door for CLI coding agents: status, login, run, review. |
| `install-agent-clis.sh` | Installs the coding-agent CLIs and SDKs; idempotent. |
| `setup-agent-harness.sh` | Setup and health check for Harness², Ollama, Zed and Zeus. |

Used by: Users run these from the repository root. README.md and docs/ reference the run_*.sh scripts.
