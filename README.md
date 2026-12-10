# python-greeter

The simplest possible Python greeter, used to test the dev-workflow skills end to end.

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
```

## Run
```bash
.venv/bin/python -m greeter Alice   # Hello, Alice!
.venv/bin/python -m greeter         # Hello, World!
```
(Command line not built yet: see T-002 in tasks/backlog.json.)

## Test
```bash
.venv/bin/python -m pytest -q
```
