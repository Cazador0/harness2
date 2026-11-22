# third_party/lab_runner/

Runner assets derived from harveyai/harvey-labs. See PROVENANCE.md.

| File | Purpose |
|---|---|
| `LICENSE` | Upstream license. |
| `PROVENANCE.md` | Origin note. |
| `opencode/` | Python package that runs LAB tasks through OpenCode: run_opencode.py, render.py, render_tree.py, session.py. |
| `opencode/scripts/read_doc.py` | Text extractor for .docx, .pdf, .pptx and .xlsx, shipped to agents. |
| `tts_lab/` | Paths and answer-free task data for the Codex runner (`__init__.py`, `config.py`). |
| `adapt_runs_cx/run_codex_lab.py` | Runs one LAB task through the Codex CLI. |

Used by: `harness2/install.py` (`overlays`) copies `opencode/` to `<harvey-labs>/opencode` and the other two to `<harvey-labs>/external/`; `harness2/benchmarks/lab.py` runs them there. The three copied folders get no README of their own.
