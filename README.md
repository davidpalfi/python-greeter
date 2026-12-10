# python-greeter

The simplest possible Python greeter, used to test the dev-workflow skills end to end.

## Install
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
```

## Run
```bash
.venv/bin/python -m greeter Alice   # Hello, Alice!
.venv/bin/python -m greeter         # Hello, World!
```
(Not built yet: see tasks/backlog.json.)

## Test
```bash
.venv/bin/python -m pytest -q
```
