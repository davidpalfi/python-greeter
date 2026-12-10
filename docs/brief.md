# python-greeter: brief

## Problem
There is no small, known-good project to try out the dev-workflow skills (planning, implementer and reviewer agents, dispatcher) end to end. A deliberately tiny greeter gives a target where any failure points at the workflow, not the code.

## Users and their needs
- UN-1: A person at a terminal needs to greet someone by name, so that they get a friendly personalised message.
- UN-2: A Python developer needs to call the greeting from code, so that they can reuse it without the command line.

## Scope of the first version
In:
- A `greet(name)` function that returns a greeting string.
- A command line: `python -m greeter [NAME]` prints the greeting.
- A `--shout` option that prints the greeting in capitals.
- A `--greeting WORD` option that replaces the word `Hello`.
- Greeting several names at once.
- pytest tests named with REQ ids.

Out (non-goals):
- Other options, such as languages.
- Packaging for PyPI, a console-script entry point, a GUI or a web service.

## Constraints
Python 3.13, standard library only for the code; pytest for tests, installed in a local `.venv`. Runs on macOS and Linux.

## What "finished" looks like for the first version
`python -m greeter Alice` prints `Hello, Alice!`, `python -m greeter` prints `Hello, World!`, and every check passes — built entirely by the implementer and reviewer agents.

## Milestones
- M1: Greeter works from code and from the command line (UN-1, UN-2)
- M2: `--shout` works from the command line (UN-1)
- M3: `--greeting` works from the command line (UN-1)
- M4: several names in one greeting (UN-1)
