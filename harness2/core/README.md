# harness2/core/

Method code that knows nothing about a specific benchmark or agent framework: recursion, prompts, selection, the experience library and budget accounting.

| File | Purpose |
|---|---|
| `__init__.py` | Package docstring summarising the method. |
| `spec.py` | The benchmark seam: `BenchmarkAdapter`, `BenchSpec`, `BenchPrompts`. |
| `tree.py` | The c1..c8 component tree: read, validate, write, diff, per `SurfaceSpec`. |
| `schedule.py` | Namespaces, seeded stream order, and the task, domain and sweep drivers. |
| `recursion.py` | Parallel and sequential task-level recursion at R = 4k rollouts, P = 3k stages. |
| `ledger.py` | Budget accounting for one (task, mode). |
| `context.py` | Builds the evidence tree a proposer reads, with leak guards. |
| `prompts.py` | Every stage prompt the method sends. |
| `proposer.py` | Improver sessions in an isolated workspace (OpenCode or Claude CLI). |
| `selection.py` | Blind, answer-free selection of a final output, then reflection. |
| `library.py` | Per-domain experience library of adopted harnesses. |
| `runmark.py` | Completion markers and harness fingerprints for rollout reuse. |
| `judge.py` | Scores the selected run after selection; the method never imports it. |
| `report.py` | Turns judged rows into the per-benchmark figure. |
| `manifest.py` | Model and harness provenance attached to reports. |
| `pareto.py` | Cost-per-pass and Pareto analysis; only tests import it today. |
| `sandbox.py` | Sandbox and egress guards; only tests import it today. |

Used by: `harness2/cli/run_sweep.py` and `harness2/cli/demo.py` call `schedule`; `cli/judge.py` and `cli/report.py` call `judge` and `report`. The adapters in `harness2/benchmarks/` and `harness2/substrate/` import `spec`, `tree` and `runmark`.
