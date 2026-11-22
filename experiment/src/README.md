# experiment/src/

The `harness2_ml` OCaml library: a port of the core method, checked against Python by `experiment/scripts/parity.py`.

| File | Purpose |
|---|---|
| `dune` | Library stanza for `harness2_ml`. |
| `spec.ml` | Benchmark seam (core/spec.py). |
| `tree.ml` | c1..c8 components as a variant (core/tree.py). |
| `budget.ml, budget.mli` | Per-mode budget plan and ledger (core/ledger.py). |
| `context.ml, context.mli` | Sealed evidence trees and leak guards (core/context.py). |
| `recursion.ml` | Parallel and sequential recursion (core/recursion.py). |
| `schedule.ml` | Task stream scheduling (core/schedule.py). |
| `selection.ml` | Blind selection and reflection (core/selection.py). |
| `library.ml` | Per-domain experience library (core/library.py). |
| `proposer.ml` | Improver and selector channel (core/proposer.py). |
| `prompts.ml` | Stage prompts, read from Python through export_prompt.py. |
| `runmark.ml` | Harness fingerprints (core/runmark.py). |
| `demo.ml` | Deterministic local benchmark (harness2/demo.py). |
| `jev.ml` | Unwired Jev channel seam. |
| `py_random.ml` | Bit-exact CPython `random.Random`. |
| `sha1.ml` | SHA-1 matching hashlib. |
| `json.ml` | Minimal JSON emitter. |
| `fs.ml` | Filesystem helpers. |
| `glob.ml` | `fnmatch` for the leak guards. |
| `rx.ml` | Locked wrapper over `Str`. |

Used by: `experiment/bin/main.ml` and `experiment/test/test_harness2_ml.ml` link it.
