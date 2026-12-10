# Progress

## Current state
Both requirements are built. `greeter.greet()` (REQ-001, done) is tested in `tests/test_greet.py`. The command line `python -m greeter [NAME]` (REQ-002) is in `greeter/__main__.py`, tested in `tests/test_cli.py` via subprocess; T-002 is in review. trace.py reports no gaps. Nothing else is in the backlog.

## Recent sessions
### 2026-12-10, T-002
- Did: `greeter/__main__.py` with argparse (optional NAME); 4 REQ002 tests, one per criterion; spec and README updated.
- Open: nothing.

### 2026-12-10, T-001
- Did: `greet(name="")` in `greeter/__init__.py`; 7 REQ001 tests pass; spec and README updated.
- Open: trace.py reports REQ-002 without tests (expected until T-002).

### 2026-12-10, setup
- Did: planning and project files; smoke test passes.
- Open: T-001 and T-002 not started.
