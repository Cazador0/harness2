"""Verify all 12 market-sector ontology skills integrate cleanly into harness2 c1..c8 surfaces."""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

from harness2.core import context as C
from harness2.core import tree as T
from harness2.substrate.codex import CODEX_SURFACE
from harness2.substrate.opencode import OPENCODE_SURFACE

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / ".agents" / "skills"
SCRIPT_PATH = SKILLS_ROOT / "market-sector-ontology" / "scripts" / "refresh_sector_ontology.py"


def _load_ontology_module():
    spec = importlib.util.spec_from_file_location("refresh_sector_ontology_h2", SCRIPT_PATH)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


class TestSectorOntologyHarnessIntegration(unittest.TestCase):
    def test_repo_skills_and_cheatsheet_validate_on_both_surfaces(self) -> None:
        self.assertTrue((ROOT / "docs" / "MARKET_SECTORS_CHEATSHEET.md").is_file())
        mod = _load_ontology_module()
        self.assertEqual(len(mod.ALL_SECTOR_SKILL_NAMES), 12)
        for name in mod.ALL_SECTOR_SKILL_NAMES:
            self.assertTrue((SKILLS_ROOT / name / "SKILL.md").is_file(), f"Missing {name}")

        with tempfile.TemporaryDirectory() as tmp:
            for surface in (OPENCODE_SURFACE, CODEX_SURFACE):
                dest = Path(tmp) / surface.name
                res = mod.export_harness2_tree(SKILLS_ROOT, dest, surface_name=surface.name)
                self.assertEqual(res["skills"], 12)
                self.assertLessEqual(res["always_on_chars"], surface.always_on_max)

                loaded = T.read_tree(surface, dest)
                census = T.validate(surface, loaded)
                self.assertEqual(census["skills"], 12)
                C.assert_tree_has_no_grader_verdicts(loaded)


if __name__ == "__main__":
    unittest.main()
