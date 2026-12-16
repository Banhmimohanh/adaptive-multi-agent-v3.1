"""Run a local V3.1 plan or inspect its SQLite state."""

import argparse
import json
import sqlite3
from pathlib import Path

from . import resume, start, status


def main():
    parser = argparse.ArgumentParser(prog="python -m runtime")
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("start", "resume", "status"):
        sub = commands.add_parser(command)
        if command == "start":
            sub.add_argument("plan", type=Path)
        sub.add_argument("--state", required=True, type=Path)
        if command != "status":
            sub.add_argument("--background", action="store_true")

    args = parser.parse_args()
    try:
        if args.command == "start":
            with args.plan.open(encoding="utf-8-sig") as source:
                plan = json.load(source)
            report = start(plan, args.state, background=args.background)
        elif args.command == "resume":
            report = resume(args.state, background=args.background)
        else:
            report = status(args.state)
    except (OSError, RuntimeError, ValueError, sqlite3.Error) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")

    print(json.dumps(report))
    return int(args.command != "status" and report["status"] == "failed")


if __name__ == "__main__":
    raise SystemExit(main())
