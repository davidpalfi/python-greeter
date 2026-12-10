"""Tests for the `python -m greeter` command line (REQ-002)."""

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


def test_REQ002_greets_name_argument():
    result = run_cli("Alice")
    assert result.returncode == 0
    assert result.stdout == "Hello, Alice!\n"


def test_REQ002_no_argument_greets_world():
    result = run_cli()
    assert result.returncode == 0
    assert result.stdout == "Hello, World!\n"


def test_REQ002_help_prints_usage_and_exits_zero():
    result = run_cli("--help")
    assert result.returncode == 0
    assert "usage:" in result.stdout.lower()


def test_REQ002_more_than_one_name_is_usage_error():
    result = run_cli("Alice", "Bob")
    assert result.returncode != 0
    assert result.stdout == ""
    assert "usage:" in result.stderr.lower()
    assert "error" in result.stderr.lower()
