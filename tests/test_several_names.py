"""Tests for greeting several names on the command line (REQ-005)."""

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


def test_REQ005_two_names_joined_with_and():
    result = run_cli("Alice", "Bob")
    assert result.returncode == 0
    assert result.stdout == "Hello, Alice and Bob!\n"
    assert result.stderr == ""


def test_REQ005_three_names_comma_then_and():
    result = run_cli("Alice", "Bob", "Carol")
    assert result.returncode == 0
    assert result.stdout == "Hello, Alice, Bob and Carol!\n"


def test_REQ005_four_names_no_comma_before_and():
    result = run_cli("Alice", "Bob", "Carol", "Dave")
    assert result.returncode == 0
    assert result.stdout == "Hello, Alice, Bob, Carol and Dave!\n"


def test_REQ005_one_name_prints_as_before():
    result = run_cli("Alice")
    assert result.returncode == 0
    assert result.stdout == "Hello, Alice!\n"


def test_REQ005_no_name_prints_as_before():
    result = run_cli()
    assert result.returncode == 0
    assert result.stdout == "Hello, World!\n"


def test_REQ005_options_apply_to_several_names():
    result = run_cli("--greeting", "Hi", "--shout", "Alice", "Bob")
    assert result.returncode == 0
    assert result.stdout == "HI, ALICE AND BOB!\n"
