"""Tests for the `--greeting` option of `python -m greeter` (REQ-004)."""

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


def test_REQ004_greeting_with_name_prints_custom_word():
    result = run_cli("--greeting", "Hi", "Alice")
    assert result.returncode == 0
    assert result.stdout == "Hi, Alice!\n"


def test_REQ004_greeting_with_shout_and_no_name_prints_uppercase_world():
    result = run_cli("--greeting", "Hi", "--shout")
    assert result.returncode == 0
    assert result.stdout == "HI, WORLD!\n"


def test_REQ004_without_greeting_word_stays_hello():
    result = run_cli("Alice")
    assert result.returncode == 0
    assert result.stdout == "Hello, Alice!\n"
