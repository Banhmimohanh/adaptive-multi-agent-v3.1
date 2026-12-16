"""Write a separate migrated/profile policy proposal. Never replace the input."""

import argparse
import json
from pathlib import Path

from validate_policy import DEFAULT, ROOT, merge_missing, validate


def proposal(source, profile=None):
    current = json.loads(Path(source).read_text(encoding="utf-8"))
    defaults = json.loads(DEFAULT.read_text(encoding="utf-8"))
    result = merge_missing(current, defaults)
    if profile:
        overrides = json.loads(Path(profile).read_text(encoding="utf-8"))
        result = merge_missing(overrides, result)
    return validate(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--profile", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = proposal(args.source, args.profile)
    with args.output.open("x", encoding="utf-8") as output:
        output.write(json.dumps(data, indent=2) + "\n")
    print(f"Proposal written: {args.output}. Review before applying; original unchanged.")
