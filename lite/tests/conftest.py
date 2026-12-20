from pathlib import Path

import pytest

from harness2_lite.cli import setup
from harness2_lite.workspace import Workspace


@pytest.fixture
def ws(tmp_path: Path) -> Workspace:
    w = Workspace(tmp_path / "ws")
    setup(w, "demo", None)
    return w


def quiet(_msg: str) -> None:
    pass
