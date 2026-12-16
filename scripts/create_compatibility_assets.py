"""Maintainer-only initial fixture generator. Never run automatically in CI."""

import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "3c8e609e8801c042eefc0134897449dcbb7d9c5a"


def baseline(path):
    return subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)


def shape(value):
    if isinstance(value, dict):
        return {"type": "object", "properties": {k: shape(v) for k, v in value.items()},
                "required": list(value), "additionalProperties": True}
    if value is None:
        return {"type": ["number", "null"], "minimum": 0}
    if isinstance(value, list):
        return {"type": "array", "items": shape(value[0]) if value else {}}
    return {"type": {str: "string", bool: "boolean", int: "integer"}[type(value)], "default": value}


def write(path, data):
    path = ROOT / path
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise FileExistsError(f"Refusing to overwrite fixture: {path}")
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    policy = json.loads(baseline("adaptive-multi-agent/policy.json"))
    schema = {"$schema": "https://json-schema.org/draft/2020-12/schema",
              "title": "AMA advisory policy", **shape(policy)}
    for key in ("max_concurrent_workers", "max_delegation_depth", "max_retry_attempts_per_route",
                "max_fallback_routes_per_task", "max_improvement_iterations", "max_replan_iterations"):
        schema["properties"][key]["minimum"] = 1
    schema["properties"]["provider_cooldown_seconds"]["minimum"] = 0
    schema["properties"]["context_checkpoint_percent"].update(minimum=1, maximum=100)
    schema["properties"]["default_mode"]["enum"] = ["auto", "QUICK", "STANDARD", "DEEP", "SWARM", "RECOVERY"]
    write("schemas/policy.schema.json", schema)
    skill = baseline("adaptive-multi-agent/SKILL.md").replace(b"\r\n", b"\n")
    write("tests/fixtures/v3.1.json", {
        "baseline": BASELINE, "skill_sha256": hashlib.sha256(skill).hexdigest(),
        "modules": re.findall(r"^## (\d+)\. (.+)$", skill.decode(), re.M), "policy": policy,
    })
    profiles = {
        "minimal": {"default_mode": "QUICK", "max_concurrent_workers": 1},
        "balanced": {}, "performance": {"max_concurrent_workers": 4},
        "cost-saving": {"max_concurrent_workers": 2, "prefer_free_models": True},
        "free-models-only": {"prefer_free_models": True, "additional_paid_budget_usd": 0,
                             "allow_unapproved_new_charges": False},
        "high-autonomy": {"default_mode": "STANDARD"}, "research": {"default_mode": "STANDARD"},
        "software-development": {"independent_review_for_critical_tasks": True},
        "security-review": {"default_mode": "DEEP", "independent_review_for_critical_tasks": True},
    }
    for name, overrides in profiles.items():
        write(f"examples/profiles/{name}.json", overrides)
