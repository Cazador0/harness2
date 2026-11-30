"""Verify that adk-python, adk-python-community, and adk-data-science live natively in harness2."""

import importlib.util
import unittest
from pathlib import Path

import google.adk
import google.adk_community


class TestNativeAdkSubmodules(unittest.TestCase):
    def test_submodules_present_and_editable(self) -> None:
        root = Path(__file__).resolve().parents[1]
        gitmodules = (root / ".gitmodules").read_text(encoding="utf-8")
        for repo in ("adk-python", "adk-python-community", "adk-data-science"):
            self.assertIn(f"third_party/{repo}", gitmodules)

        tp = (root / "third_party").resolve()
        self.assertTrue((tp / "adk-python" / "pyproject.toml").is_file())
        self.assertTrue((tp / "adk-python-community" / "pyproject.toml").is_file())
        self.assertTrue(
            (tp / "adk-data-science" / "python" / "agents" / "data-science" / "pyproject.toml").is_file()
        )

        self.assertTrue(Path(google.adk.__file__).resolve().is_relative_to(tp / "adk-python"))
        self.assertTrue(
            Path(google.adk_community.__file__).resolve().is_relative_to(tp / "adk-python-community")
        )
        ds_spec = importlib.util.find_spec("data_science")
        self.assertIsNotNone(ds_spec)
        assert ds_spec is not None and ds_spec.origin is not None
        self.assertTrue(Path(ds_spec.origin).resolve().is_relative_to(tp / "adk-data-science"))


if __name__ == "__main__":
    unittest.main()
