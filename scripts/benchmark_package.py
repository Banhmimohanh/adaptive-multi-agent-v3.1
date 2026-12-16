"""Measure local release validation and fresh project installation."""

import argparse
import math
import platform
import statistics
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter


SCRIPTS = Path(__file__).resolve().parent
WARMUPS = 2


def measure(script, arguments=()):
    start = perf_counter()
    result = subprocess.run(
        [sys.executable, str(SCRIPTS / script), *arguments],
        capture_output=True,
        text=True,
    )
    if result.returncode:
        sys.exit(result.stderr.strip() or f"{script} failed with exit code {result.returncode}")
    return (perf_counter() - start) * 1000


def summarize(label, samples):
    ordered = sorted(samples)
    p95 = ordered[math.ceil(len(ordered) * 0.95) - 1]
    print(f"{label}: median {statistics.median(ordered):.1f} ms; p95 {p95:.1f} ms")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=15, help="Measured trials per operation (5-100).")
    args = parser.parse_args()
    if not 5 <= args.runs <= 100:
        parser.error("--runs must be between 5 and 100")

    validation = []
    installation = []
    for _ in range(args.runs + WARMUPS):
        validation.append(measure("validate_package.py"))
        with TemporaryDirectory(prefix="adaptive-multi-agent-bench-") as folder:
            installation.append(measure("install_skill.py", ("--project", folder)))

    print(f"{platform.system()} {platform.machine()}, Python {platform.python_version()}")
    print(f"{args.runs} measured trials per operation after {WARMUPS} warmups")
    summarize("Validate the ZIP and source", validation[WARMUPS:])
    summarize("Install into a fresh project", installation[WARMUPS:])


if __name__ == "__main__":
    main()
