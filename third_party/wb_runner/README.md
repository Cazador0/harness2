# third_party/wb_runner/

Harbor agents and harness configs derived from Tencent/workbuddy-bench. See PROVENANCE.md.

| File | Purpose |
|---|---|
| `LICENSE` | Upstream license. |
| `PROVENANCE.md` | Origin note; setup does not copy it. |
| `agents/oc_agent.py` | OpenCode `BaseInstalledAgent`: provider block, bun-run CLI, ATIF events. |
| `agents/oc_harness_agent.py` | OcAgent that installs harness components from WB_HARNESS_WS. |
| `agents/codex_agent.py` | `codex exec` agent: generated codex provider config, one turn, ATIF events. |
| `agents/codex_harness_agent.py` | CodexAgent that installs the codex_root surface from WB_HARNESS_WS. |
| `configs/` | Harness configs; see configs/README.md. |

Used by: `harness2/install.py` (`overlays`) copies `agents/` to `<workbuddy-bench>/src/workbuddy_bench/agents` and `configs/harnesses/` to `<workbuddy-bench>/configs/harnesses`. Those copied folders get no README, so the copies add no files to upstream directories. `harness2/benchmarks/workbuddy.py` picks the agent per substrate.
