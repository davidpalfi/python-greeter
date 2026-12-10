# python-greeter: spec

How the requirements are built. It describes the code as it is, not plans: agents keep it in step with the code.

## Architecture
A single Python package, `greeter/`. `greeter/__init__.py` holds `greet()` (REQ-001). The `python -m greeter` entry point in `greeter/__main__.py` (REQ-002) is not built yet.

## Data model
None. No state or storage.

## Interfaces
- Python: `greeter.greet(name: str = "") -> str` (REQ-001). Strips leading and trailing whitespace from `name`; an empty or blank name becomes `"World"`. Returns `"Hello, <name>!"`.
- CLI: `python -m greeter [NAME]`, using `argparse` (planned, REQ-002).

## Constraints and conventions
- Python 3.13, standard library only for the code.
- Keep it minimal: no options beyond those in the requirements.

## Testing approach
- pytest, installed in `.venv` from `requirements-dev.txt`; tests live in `tests/`.
- Test names include the REQ id, e.g. `test_REQ001_greets_name`.
- CLI tests run `python -m greeter` with `subprocess` using `sys.executable`, checking stdout, stderr and the exit code.
- The `checks` command is `.venv/bin/python -m pytest -q`.

## Decisions
- 2026-12-10: argparse for the CLI. Why: standard library, gives `--help` and usage errors for free. Instead of: click, manual `sys.argv` parsing.
