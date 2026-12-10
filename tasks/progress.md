# Progress

## Current state
All five requirements are built. `greeter.greet(name="", greeting="Hello")` is in `greeter/__init__.py`; REQ-001 is tested in `tests/test_greet.py`. The command line `python -m greeter [NAME ...]` (REQ-002) is in `greeter/__main__.py`, tested in `tests/test_cli.py` via subprocess. `--shout` (REQ-003) upper-cases the output (`tests/test_shout.py`). `--greeting WORD` (REQ-004) sets the greeting word (`tests/test_greeting.py`). Several names (REQ-005) are joined by `join_names()` in the CLI ("A, B and C"), tested in `tests/test_several_names.py`; REQ-002's withdrawn usage-error test was removed. T-005 is in review. trace.py reports no gaps. Nothing else is in the backlog.

## Recent sessions
### 2026-12-10, T-005
- Did: `nargs="*"` names and `join_names()` in the CLI; 6 REQ005 tests; removed the withdrawn REQ-002 usage-error test (planner-approved); spec and README updated.
- Open: blank names among several (`"" Bob`) are dropped; REQ-005 does not say.

### 2026-12-10, T-004
- Did: `greeting` keyword on `greet()` (default "Hello") and `--greeting WORD` option in the CLI; 3 REQ004 tests, one per criterion; spec and README updated.
- Open: `--greeting ""` or a blank word is not specified by REQ-004; it is used as given.

### 2026-12-10, T-003
- Did: `--shout` store_true flag in `greeter/__main__.py` (upper-cases `greet()` output); 3 REQ003 tests, one per criterion; spec and README updated.
- Open: nothing.

### 2026-12-10, T-002
- Did: `greeter/__main__.py` with argparse (optional NAME); 4 REQ002 tests, one per criterion; spec and README updated.
- Open: nothing.

### 2026-12-10, T-001
- Did: `greet(name="")` in `greeter/__init__.py`; 7 REQ001 tests pass; spec and README updated.
- Open: trace.py reports REQ-002 without tests (expected until T-002).
