# python-greeter

The simplest possible Python greeter, used to test the dev-workflow skills end to end.

> **An example of [dev-workflow](https://github.com/davidpalfi/claude-skills/blob/main/plugins/dev-workflow/README.md).** This project was planned with the plugin and built entirely by its AI agents: an implementer wrote the tests and code for each backlog item, a reviewer checked it, and a dispatcher merged only what passed. The code is deliberately tiny; the process is what to look at:
> - [`docs/brief.md`](docs/brief.md) and [`docs/requirements.md`](docs/requirements.md): the user needs and the requirements with their acceptance criteria.
> - [`tasks/backlog.json`](tasks/backlog.json): the backlog items the agents worked from, with their notes.
> - [`tasks/reviews/`](tasks/reviews): the reviewer's verdict on each item.
> - Tests named with their requirement, such as `test_REQ004_…` in [`tests/`](tests).
> - The git log: each item's commits, from `T-004: tests for REQ-004` to `T-004: approved by the reviewer`, and the refinement commits in between.

## Install
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
```

## Use from Python
```python
from greeter import greet
greet("Alice")   # 'Hello, Alice!'
greet()          # 'Hello, World!'
greet("Alice", greeting="Hi")   # 'Hi, Alice!'
```

## Run
```bash
.venv/bin/python -m greeter Alice   # Hello, Alice!
.venv/bin/python -m greeter         # Hello, World!
.venv/bin/python -m greeter --shout Alice   # HELLO, ALICE!
.venv/bin/python -m greeter --greeting Hi Alice   # Hi, Alice!
.venv/bin/python -m greeter --greeting Hi --shout # HI, WORLD!
.venv/bin/python -m greeter Alice Bob Carol   # Hello, Alice, Bob and Carol!
```
`--help` shows usage. Several names are joined with `, `, the last two with ` and `.

## Test
```bash
.venv/bin/python -m pytest -q
```

## License

MIT. See [LICENSE](LICENSE).
