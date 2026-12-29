from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


def test_module_entry_prints_help() -> None:
    python_root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["PYTHONPATH"] = str(python_root)
    result = subprocess.run(
        [sys.executable, "-m", "gear.training.cli.controller", "--help"],
        cwd=python_root,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert "usage:" in result.stdout
