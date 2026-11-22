# third_party/patches/

Compatibility diffs applied to the pinned upstream checkouts.

| File | Purpose |
|---|---|
| `job-bench-eval-judge.diff` | JobBench judge changes. |
| `harvey-labs-judge-vertex-anthropic.diff` | LAB judge on Vertex Anthropic. |
| `workbuddy-bench-runtime.diff` | WorkBuddy runtime changes. |
| `opencode-compat.diff` | OpenCode compatibility changes. |

Used by: `harness2/install.py` (`PATCHES`) applies them with `git apply` during `harness2-setup`. dependencies/ASSETS.json pins their checksums.
