# harness2/substrate/

The two agent frameworks a solver rollout can run in, behind one interface.

| File | Purpose |
|---|---|
| `__init__.py` | Exports `OpencodeSubstrate` and `CodexSubstrate`. |
| `base.py` | The `Substrate` interface. |
| `opencode.py` | OpenCode: `OPENCODE_SURFACE`, three install modes, event-stream renderer. |
| `codex.py` | codex-cli: `CODEX_SURFACE`, one install mode, JSONL renderer. |
| `tools/` | Editing primitives for agent sessions. |

Used by: The three adapters in `harness2/benchmarks/` construct a substrate for the `oc` or `cx` cell. `harness2/demo.py`, `harness2/preflight.py` and `experiment/scripts/export_prompt.py` import `opencode.py`.
