"""A tiny greeter: greet(name) and `python -m greeter [NAME]`."""

__all__ = ["greet"]


def greet(name: str = "") -> str:
    """Return "Hello, <name>!", or "Hello, World!" if name is empty or blank.

    Leading and trailing whitespace in name is stripped (REQ-001).
    """
    name = name.strip() or "World"
    return f"Hello, {name}!"
