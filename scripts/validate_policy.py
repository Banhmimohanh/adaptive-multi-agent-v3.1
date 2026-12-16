"""Validate AMA policy semantics without dependencies; optionally validate its schema."""

import argparse
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "adaptive-multi-agent/policy.json"
FACTORS = {"complexity", "uncertainty", "dependencies", "consequence", "verification_difficulty"}
EFFORTS = ["minimal", "low", "medium", "high", "maximum"]


def validate(value):
    defaults = json.loads(DEFAULT.read_text(encoding="utf-8"))

    def structure(current, exemplar, path="policy"):
        if isinstance(exemplar, dict):
            if not isinstance(current, dict):
                raise ValueError(f"{path} must be an object")
            for key, expected in exemplar.items():
                if key not in current:
                    raise ValueError(f"Missing {path}.{key}")
                structure(current[key], expected, f"{path}.{key}")
        elif exemplar is not None and type(current) is not type(exemplar):
            raise ValueError(f"Invalid type for {path}")

    structure(value, defaults)
    for key in ("max_concurrent_workers", "max_delegation_depth", "max_retry_attempts_per_route",
                "max_fallback_routes_per_task", "max_improvement_iterations", "max_replan_iterations"):
        if value[key] < 1:
            raise ValueError(f"{key} must be positive")
    if value["provider_cooldown_seconds"] < 0 or not 1 <= value["context_checkpoint_percent"] <= 100:
        raise ValueError("Invalid cooldown or checkpoint")
    if value["default_mode"] not in ["auto", "QUICK", "STANDARD", "DEEP", "SWARM", "RECOVERY"]:
        raise ValueError("Unknown default_mode")
    budget = value["additional_paid_budget_usd"]
    if budget is not None and (type(budget) not in (int, float) or not 0 <= budget < float("inf")):
        raise ValueError("Paid budget must be null or a finite nonnegative number")
    effort = value["adaptive_reasoning"]
    weights = effort["score_weights"]
    if set(weights) != FACTORS or sum(weights.values()) != 100 or any(x < 0 for x in weights.values()):
        raise ValueError("Weights must be nonnegative integers summing to 100")
    bands = effort["score_bands"]
    if len(bands) != 5:
        raise ValueError("Five score bands required")
    start = 0
    for band, name in zip(bands, EFFORTS):
        if (set(band) != {"min", "max", "effort"} or type(band["min"]) is not int
                or type(band["max"]) is not int or band["min"] != start
                or band["max"] < start or band["effort"] != name):
            raise ValueError("Score bands must cover 0–100 contiguously in effort order")
        start = band["max"] + 1
    if start != 101 or effort["critical_task_floor"] not in EFFORTS:
        raise ValueError("Invalid effort range or floor")
    for key in ("max_effort_escalations_per_task", "max_quality_reassessments_per_task"):
        if effort[key] < 0:
            raise ValueError(f"{key} cannot be negative")
    limit = effort["thinking_token_budget"]["per_task_limit"]
    if limit is not None and (type(limit) is not int or limit < 0):
        raise ValueError("Thinking token limit must be null or a nonnegative integer")
    return value


def merge_missing(existing, defaults):
    """Return a copy with missing defaults; never replace existing values or extensions."""
    result = copy.deepcopy(existing)
    for key, default in defaults.items():
        if key not in result:
            result[key] = copy.deepcopy(default)
        elif isinstance(default, dict) and isinstance(result[key], dict):
            result[key] = merge_missing(result[key], default)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("policy", nargs="?", type=Path, default=DEFAULT)
    parser.add_argument("--schema", action="store_true", help="also use jsonschema (development dependency)")
    args = parser.parse_args()
    policy = json.loads(args.policy.read_text(encoding="utf-8"))
    validate(policy)
    if args.schema:
        import jsonschema
        schema = json.loads((ROOT / "schemas/policy.schema.json").read_text(encoding="utf-8"))
        jsonschema.Draft202012Validator.check_schema(schema)
        jsonschema.Draft202012Validator(schema).validate(policy)
    print(f"OK: {args.policy.name} policy" + (" and JSON Schema" if args.schema else " semantics"))
