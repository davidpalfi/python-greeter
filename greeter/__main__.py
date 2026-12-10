"""Command line: `python -m greeter [NAME]` (REQ-002)."""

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
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
