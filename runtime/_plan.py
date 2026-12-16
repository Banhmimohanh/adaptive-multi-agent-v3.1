"""Validate data-only plans and supply the local worker adapter API."""

from collections.abc import Callable
from dataclasses import dataclass
from graphlib import CycleError, TopologicalSorter
from heapq import heappop, heappush


class TransientFailure(Exception):
    """An adapter is temporarily unavailable; another route can be tried."""


@dataclass(frozen=True)
class Adapter:
    """A trusted, local text callback. Set replay_safe only for safe replays."""

    run: Callable[[str], str]
    replay_safe: bool = False


def _text(text):
    return text


def _unavailable(text):
    raise TransientFailure("adapter is temporarily unavailable")


def adapter_registry(adapters):
    registry = {"text": Adapter(_text, True), "unavailable": Adapter(_unavailable, True)}
    for name, adapter in (adapters or {}).items():
        _text_field(name, "adapter name")
        if name in registry:
            raise ValueError(f"cannot replace built-in adapter {name!r}")
        if not isinstance(adapter, Adapter) or not callable(adapter.run):
            raise ValueError(f"adapter {name!r} must be an Adapter with a callable")
        if type(adapter.replay_safe) is not bool:
            raise ValueError(f"adapter {name!r} replay_safe must be a boolean")
        registry[name] = adapter
    return registry


def _text_field(value, label, *, allow_empty=False):
    if not isinstance(value, str) or (not allow_empty and not value.strip()):
        raise ValueError(f"{label} must be a {'string' if allow_empty else 'nonempty string'}")
    value.encode("utf-8")


def _array(value, label):
    if not isinstance(value, list):
        raise ValueError(f"{label} must be an array")
    return value


def _integer(value, label, minimum=0, maximum=(1 << 63) - 1):
    if type(value) is not int or not minimum <= value <= maximum:
        raise ValueError(f"{label} must be an integer from {minimum} to {maximum}")


def _fields(value, label, required, optional=()):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    if missing := required - value.keys():
        raise ValueError(f"{label} is missing: {', '.join(sorted(missing))}")
    if unknown := value.keys() - (required | set(optional)):
        raise ValueError(f"{label} has unsupported fields: {', '.join(sorted(map(str, unknown)))}")


def validate_plan(plan, registry):
    _fields(plan, "plan", {"budget", "workers", "tasks"}, {"failure_threshold", "cooldown_seconds"})
    threshold = plan.get("failure_threshold", 1)
    cooldown = plan.get("cooldown_seconds", 120)
    _integer(plan["budget"], "budget")
    _integer(threshold, "failure_threshold", minimum=1)
    if type(cooldown) not in (int, float) or not 0 <= cooldown <= 86400:
        raise ValueError("cooldown_seconds must be a number from 0 to 86400")

    worker_ids = set()
    for index, worker in enumerate(_array(plan["workers"], "workers")):
        label = f"workers[{index}]"
        _fields(worker, label, {"id", "roles", "model", "cost", "handler"})
        for field in ("id", "model", "handler"):
            _text_field(worker[field], f"{label}.{field}")
        _integer(worker["cost"], f"{label}.cost")
        for role in _array(worker["roles"], f"{label}.roles"):
            _text_field(role, f"{label}.roles item")
        if worker["id"] in worker_ids:
            raise ValueError(f"duplicate worker ID {worker['id']!r}")
        worker_ids.add(worker["id"])
    authorize_workers(plan, registry)

    tasks = _array(plan["tasks"], "tasks")
    if not tasks:
        raise ValueError("a plan must define at least one task")
    task_ids = set()
    for index, task in enumerate(tasks):
        label = f"tasks[{index}]"
        _fields(task, label, {"id", "role", "input", "ratings", "requires", "expect"})
        for field in ("id", "role", "input", "expect"):
            _text_field(task[field], f"{label}.{field}", allow_empty=field == "input")
        ratings = _array(task["ratings"], f"{label}.ratings")
        if len(ratings) != 5:
            raise ValueError(f"{label}.ratings must have five entries")
        for rating in ratings:
            _integer(rating, f"{label}.ratings item", maximum=4)
        for dependency in _array(task["requires"], f"{label}.requires"):
            _text_field(dependency, f"{label}.requires item")
        if task["id"] in task_ids:
            raise ValueError(f"duplicate task ID {task['id']!r}")
        task_ids.add(task["id"])

    for task in plan["tasks"]:
        if unknown := set(task["requires"]) - task_ids:
            raise ValueError(f"task {task['id']!r} requires unknown IDs: {', '.join(sorted(unknown))}")
    ordered_tasks(plan["tasks"])
    return {**plan, "failure_threshold": threshold, "cooldown_seconds": cooldown}


def authorize_workers(plan, registry):
    for worker in plan["workers"]:
        if worker["handler"] not in registry:
            raise ValueError(f"worker {worker['id']!r} uses unauthorized adapter {worker['handler']!r}")


def ordered_tasks(tasks):
    positions = {task["id"]: index for index, task in enumerate(tasks)}
    graph = TopologicalSorter({task["id"]: task["requires"] for task in tasks})
    try:
        graph.prepare()
    except CycleError as error:
        raise ValueError(f"task dependency cycle: {' -> '.join(error.args[1])}") from None

    ready = []
    ordered = []
    while graph.is_active():
        for task_id in graph.get_ready():
            heappush(ready, positions[task_id])
        task = tasks[heappop(ready)]
        ordered.append(task)
        graph.done(task["id"])
    return ordered


def recommendation(ratings):
    # Shipped V3.1 weights and half-up rounding from the policy rubric.
    score = (sum(weight * rating for weight, rating in zip((30, 25, 15, 20, 10), ratings)) + 2) // 4
    bands = ((85, "maximum"), (65, "high"), (40, "medium"), (20, "low"), (0, "minimal"))
    return score, next(effort for minimum, effort in bands if score >= minimum)
