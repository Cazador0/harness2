# Third-party code and data

Benchmark tools are downloaded into this directory and excluded from version
control. Pins are defined in `harness2/config.py`; setup commands are in the
[benchmark guides](../docs/BENCHMARKS.md).

| Upstream | License | Release integration |
|---|---|---|
| [Job-Bench/job-bench-eval](https://github.com/Job-Bench/job-bench-eval) | Apache 2.0 | Derived Codex shell runner, baseline harnesses, and judge patch |
| [harveyai/harvey-labs](https://github.com/harveyai/harvey-labs) | MIT | Derived LAB runners and Vertex judge patch |
| [Tencent/workbuddy-bench](https://github.com/Tencent/workbuddy-bench) | Custom Tencent license | Derived Harbor agents, harness configs, and runtime patch |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | MIT | Runtime dependency and compatibility patch |

The WorkBuddy license includes a territorial limitation concerning use within
the European Union. The derived runners, the patches, and the upstream license
notices that cover them are bundled in [`third_party/`](../third_party/README.md).

Dataset licenses are separate from software licenses. Data is downloaded from
its upstream distribution and is not redistributed in Harness². Generated
model configuration, cloud credentials, local task partitions, and run artifacts
are not release assets.

See [pins and patch purposes](PINNED.md).

## Folder contents

| Path | Tracked | Purpose |
|---|---|---|
| `README.md` | yes | This file. |
| `PINNED.md` | yes | Upstream pins and what each patch changes. |
| `ASSETS.json` | yes | sha256 of every bundled third_party file; `scripts/check_provenance.py` checks it. |
| `job-bench-eval/` | no | JobBench clone at its pin; `harness2-setup jb` creates it. |
| `harvey-labs/` | no | LAB clone at its pin, with the lab_runner overlays. |
| `workbuddy-bench/` | no | WorkBuddy-Bench clone at its pin, with the wb_runner overlays. |
| `opencode/` | no | OpenCode clone at its pin, with `opencode-compat.diff` applied. |
| `codex/` | no | The pinned codex-cli package and its generated home directory. |
| `tools/` | no | Node tools such as bun. |

`harness2/config.py` defines every path above as `DEPENDENCIES / <name>`.
