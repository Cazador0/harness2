# third_party/wb_runner/configs/

Harbor harness configurations for WorkBuddy-Bench.

| File | Purpose |
|---|---|
| `harnesses/opencode/_defaults.yaml` | Stock OpenCode defaults. |
| `harnesses/opencode/versions/1.14.18.yaml` | Settings for OpenCode 1.14.18. |
| `harnesses/opencode/presets/settings/v1_14.json` | OpenCode 1.14 settings preset. |
| `harnesses/opencode/docker/Dockerfile` | Image for the OpenCode agent. |
| `harnesses/opencode/CONFIG.md` | Notes on the OpenCode config fields. |
| `harnesses/oc-harness/_defaults.yaml` | Defaults for the OpenCode agent with an installed harness. |
| `harnesses/oc-harness/versions/1.14.18.yaml` | oc-harness settings for OpenCode 1.14.18. |
| `harnesses/codex-harness/_defaults.yaml` | Defaults for the Codex agent with an installed harness. |
| `harnesses/codex-harness/versions/0.144.6.yaml` | codex-harness settings for codex-cli 0.144.6. |

Used by: `harness2/install.py` copies `harnesses/` into `<workbuddy-bench>/configs/harnesses`, where Harbor loads it. Setup does not copy this folder's own files.
