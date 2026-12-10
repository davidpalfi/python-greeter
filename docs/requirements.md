# python-greeter: requirements

## REQ-001: Greet a name from code
Serves: UN-2
Acceptance criteria:
- `greeter.greet("Alice")` returns exactly `"Hello, Alice!"`.
- `greeter.greet()` with no argument returns exactly `"Hello, World!"`.
- Leading and trailing whitespace in the name is stripped: `greet("  Bob ")` returns `"Hello, Bob!"`.
- A name that is empty or only whitespace returns `"Hello, World!"`.

## REQ-002: Greet a name from the command line
Serves: UN-1
Acceptance criteria:
- `python -m greeter Alice` prints `Hello, Alice!` followed by a newline to stdout and exits with code 0.
- `python -m greeter` with no argument prints `Hello, World!` and exits with code 0.
- `python -m greeter --help` prints usage text and exits with code 0.
- (withdrawn, replaced by REQ-005) More than one name argument prints a usage error to stderr and exits with a non-zero code.

## REQ-003: Shout the greeting
Serves: UN-1
Acceptance criteria:
- `python -m greeter --shout Alice` prints `HELLO, ALICE!` followed by a newline and exits with code 0.
- `python -m greeter --shout` with no name prints `HELLO, WORLD!` and exits with code 0.
- Without `--shout`, the output is unchanged: `python -m greeter Alice` still prints `Hello, Alice!`.

## REQ-004: Choose the greeting word
Serves: UN-1
Acceptance criteria:
- `python -m greeter --greeting Hi Alice` prints `Hi, Alice!` followed by a newline and exits with code 0.
- `python -m greeter --greeting Hi --shout` prints `HI, WORLD!` and exits with code 0.
- Without `--greeting`, the greeting word stays `Hello`: `python -m greeter Alice` still prints `Hello, Alice!`.

## REQ-005: Greet several names
Serves: UN-1
Acceptance criteria:
- `python -m greeter Alice Bob` prints `Hello, Alice and Bob!` followed by a newline and exits with code 0.
- `python -m greeter Alice Bob Carol` prints `Hello, Alice, Bob and Carol!`: names joined with `, `, the last two with ` and ` (no comma before `and`).
- One name and no name print as before: `Hello, Alice!` and `Hello, World!`.
- The options still apply: `python -m greeter --greeting Hi --shout Alice Bob` prints `HI, ALICE AND BOB!`.
