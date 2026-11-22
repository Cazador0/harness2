# tests/

pytest suite for the Python release. Run `python3 -m pytest -q tests`.

| File | Purpose |
|---|---|
| `test_workflow.py` | Recursion budget, evidence, library and judging contracts through the demo adapter. |
| `test_file_editor.py` | harness2/substrate/tools/file_editor.py. |
| `test_golden_pr.py` | harness2/benchmarks/golden_pr.py. |
| `test_manifest.py` | harness2/core/manifest.py and its use in report.py. |
| `test_pareto.py` | harness2/core/pareto.py. |
| `test_sandbox_guards.py` | harness2/core/sandbox.py. |

Used by: Developers and CI. No module imports it.
