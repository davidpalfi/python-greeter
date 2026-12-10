"""A tiny greeter: greet(name) and `python -m greeter [NAME]`."""

__all__ = ["greet"]


def greet(name: str = "", greeting: str = "Hello") -> str:
    """Return "<greeting>, <name>!", or "<greeting>, World!" if name is empty or blank.

    Leading and trailing whitespace in name is stripped (REQ-001).
    greeting defaults to "Hello"; the CLI's --greeting sets it (REQ-004).
    """
    name = name.strip() or "World"
    return f"{greeting}, {name}!"
