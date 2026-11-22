# experiment/scripts/

Python helpers that connect the OCaml port to the Python release.

| File | Purpose |
|---|---|
| `export_prompt.py` | Prints one stage prompt as Python builds it; `prompts.ml` calls it. |
| `parity.py` | Runs both implementations on the demo and reports every difference. |

Used by: The OCaml binary runs `export_prompt.py` as a subprocess. Developers run `parity.py` by hand.
