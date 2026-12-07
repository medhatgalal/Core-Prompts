"""Run the bundled engos-audit-harness checks from their resource directory."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "sources" / "capability-resources" / "engos-audit-harness"


def test_scanner_self_test_passes() -> None:
    result = subprocess.run(
        [sys.executable, str(BUNDLE / "scanner.py"), "--self-test"],
        cwd=BUNDLE,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "self-test OK" in result.stdout


def test_unittest_suite_passes() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-q"],
        cwd=BUNDLE,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr + result.stdout
