# python-greeter: spec

How the requirements are built. It describes the code as it is, not plans: agents keep it in step with the code.

## Architecture
A single Python package, `greeter/`. `greeter/__init__.py` holds `greet()` (REQ-001). `greeter/__main__.py` holds the `python -m greeter` entry point (REQ-002, REQ-003, REQ-004): `main(argv=None) -> int` parses arguments with `argparse` and prints `greet(name, greeting=...)`, upper-cased when `--shout` is given.

## Data model
None. No state or storage.

## Interfaces
- Python: `greeter.greet(name: str = "", greeting: str = "Hello") -> str` (REQ-001, REQ-004). Strips leading and trailing whitespace from `name`; an empty or blank name becomes `"World"`. Returns `"<greeting>, <name>!"`, so `"Hello, <name>!"` by default. `greeting` is used as given (not stripped or validated).
- CLI: `python -m greeter [NAME]` (REQ-002). One optional positional `NAME` (default empty, so `greet()` gives `World`); prints the greeting and a newline to stdout, exit 0. `--help` prints usage, exit 0. More than one name gives an argparse usage error on stderr, exit 2.
- CLI: `--shout` flag (REQ-003). Prints the same greeting with `str.upper()` applied (`HELLO, ALICE!`, or `HELLO, WORLD!` with no name), exit 0. `greet()` itself is unchanged; the CLI does the upper-casing.
- CLI: `--greeting WORD` option (REQ-004). Passed to `greet()` as `greeting` (default `Hello`): `--greeting Hi Alice` prints `Hi, Alice!`. Combines with `--shout` (`HI, WORLD!`).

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
- 2026-12-10: `--greeting` is a keyword parameter of `greet()` with default `"Hello"`. Why: `greet()` already owns the blank-name fallback, and the default keeps REQ-001 behaviour. Instead of: the CLI rewriting the word in `greet()`'s output.
