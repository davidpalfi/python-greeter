"""Command line: `python -m greeter [--shout] [--greeting WORD] [NAME]` (REQ-002..004)."""

import argparse

from greeter import greet


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m greeter",
        description="Print a greeting.",
    )
    parser.add_argument(
        "name",
        nargs="?",
        default="",
        help="name to greet (default: World)",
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
    greeting = greet(args.name, greeting=args.greeting)
    if args.shout:
        greeting = greeting.upper()
    print(greeting)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
