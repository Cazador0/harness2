# third_party/jb_runner/

Runner assets derived from Job-Bench/job-bench-eval. See PROVENANCE.md.

| File | Purpose |
|---|---|
| `LICENSE` | Upstream license. |
| `PROVENANCE.md` | What is vendored and how it changed. |
| `run_benchmark_codex_cli_adapt.sh` | Codex launcher, close to upstream `eval/run_benchmark_codex_cli.sh`. |
| `codex_base_harness/AGENTS.md` | Codex base harness: one always-on AGENTS.md. |
| `harness_baseline_oc/` | OpenCode base harness tree: harness.yaml, systemprompt.md, guardrails.md, LongTermMEMORY.md, plugin/, scripts/, sub_agents/. |
| `harness_baseline_oc/tool_descriptions/tool_guidance.md` | Tool-use guidance component of the OpenCode base tree. |

Used by: `harness2/benchmarks/jobbench.py` returns `harness_baseline_oc/` or `codex_base_harness/` from `base_harness()` and copies the tree into agent workspaces, so neither folder gets its own README. dependencies/ASSETS.json pins every file here.
