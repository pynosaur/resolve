#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from app.core.lookup import forward, is_address, reverse
from app.utils.doc_reader import format_help, read_app_doc

NAME = "resolve"
EXIT_ERROR = 2


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def _die(message: str) -> None:
    print(f"{NAME}: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)


def main() -> int:
    args = sys.argv[1:]

    if not args or args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args[0] in ("-v", "--version"):
        print_version()
        return 0

    family = "any"
    names = []
    for arg in args:
        if arg in ("-4", "-6"):
            family = arg[1]
        elif arg.startswith("-"):
            _die(f"unknown option: {arg}")
        else:
            names.append(arg)

    if not names:
        _die("no hostname or address given")

    width = max(len(name) for name in names)
    status = 0
    for name in names:
        try:
            if is_address(name):
                records = [("PTR", reverse(name))]
            else:
                records = forward(name, family)
        except LookupError as error:
            print(f"{NAME}: {error}", file=sys.stderr)
            status = 1
            continue
        for kind, value in records:
            print(f"{name:<{width}}  {kind:<4}  {value}")
    return status


if __name__ == "__main__":
    sys.exit(main())
