"""Command line: `python -m greeter [--shout] [--greeting WORD] [NAME ...]` (REQ-002..005)."""

import argparse

from greeter import greet


def join_names(names) -> str:
    """Join names as "A", "A and B", "A, B and C" (REQ-005).

    Each name is stripped; blank names are dropped. No names gives "".
    """
    names = [name.strip() for name in names if name.strip()]
    if len(names) <= 1:
        return "".join(names)
    return ", ".join(names[:-1]) + " and " + names[-1]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m greeter",
        description="Print a greeting.",
    )
    parser.add_argument(
        "names",
        nargs="*",
        metavar="NAME",
        help="name(s) to greet (default: World)",
    )
    parser.add_argument(
        "--shout",
        action="store_true",
        help="print the greeting in upper case",
    )
    parser.add_argument(
        "--greeting",
        default="Hello",
        metavar="WORD",
        help="greeting word to use (default: Hello)",
    )
    args = parser.parse_args(argv)
    greeting = greet(join_names(args.names), greeting=args.greeting)
    if args.shout:
        greeting = greeting.upper()
    print(greeting)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
