"""Tests for the `--shout` option of `python -m greeter` (REQ-003)."""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def run_cli(*args):
    return subprocess.run(
        [sys.executable, "-m", "greeter", *args],
        capture_output=True,
        text=True,
        cwd=PROJECT_ROOT,
    )


def test_REQ003_shout_with_name_prints_uppercase():
    result = run_cli("--shout", "Alice")
    assert result.returncode == 0
    assert result.stdout == "HELLO, ALICE!\n"


def test_REQ003_shout_without_name_prints_uppercase_world():
    result = run_cli("--shout")
    assert result.returncode == 0
    assert result.stdout == "HELLO, WORLD!\n"


def test_REQ003_without_shout_output_unchanged():
    result = run_cli("Alice")
    assert result.returncode == 0
    assert result.stdout == "Hello, Alice!\n"
