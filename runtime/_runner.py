"""SQLite scheduling, budget accounting, and recovery for a local plan."""

import json
import os
import sqlite3
import subprocess
import sys
import time
from contextlib import closing, contextmanager
from pathlib import Path

from ._plan import (
    TransientFailure,
    adapter_registry,
    authorize_workers,
    ordered_tasks,
    recommendation,
    validate_plan,
)

_APPLICATION_ID = 0x41563331
_SCHEMA = (
    """CREATE TABLE job (
        id INTEGER PRIMARY KEY CHECK (id = 1), plan TEXT NOT NULL, status TEXT NOT NULL,
        budget INTEGER NOT NULL CHECK (budget >= 0),
        spent INTEGER NOT NULL CHECK (spent BETWEEN 0 AND budget)
    )""",
    """CREATE TABLE tasks (
        id TEXT PRIMARY KEY, status TEXT NOT NULL, reason TEXT, output TEXT,
        score INTEGER NOT NULL, effort TEXT NOT NULL
    )""",
    """CREATE TABLE workers (
        id TEXT PRIMARY KEY, failure_count INTEGER NOT NULL DEFAULT 0, cooldown_until REAL
    )""",
    """CREATE TABLE attempts (
        id INTEGER PRIMARY KEY, task TEXT NOT NULL REFERENCES tasks(id),
        worker TEXT NOT NULL REFERENCES workers(id), cost INTEGER NOT NULL,
        status TEXT NOT NULL, reason TEXT, probe INTEGER NOT NULL, replay_safe INTEGER NOT NULL,
        UNIQUE (task, worker)
    )""",
)


@contextmanager
def _connect(path, mode="rw"):
    with closing(sqlite3.connect(f"{path.as_uri()}?mode={mode}", uri=True)) as db:
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("PRAGMA synchronous = FULL")
        yield db


@contextmanager
def _lease(path):
    # Keep this file in place: the OS releases the SQLite lock even after a hard crash.
    lease_path = path.with_name(path.name + ".lease")
    with closing(sqlite3.connect(lease_path, timeout=0)) as lock:
        try:
            lock.execute("BEGIN EXCLUSIVE")
        except sqlite3.OperationalError as error:
            if error.sqlite_errorcode & 0xFF not in (sqlite3.SQLITE_BUSY, sqlite3.SQLITE_LOCKED):
                raise
            raise RuntimeError(f"state is already running: {path}") from None
        yield


def _initialize(db, plan):
    with db:
        db.execute("BEGIN IMMEDIATE")
        if (
            db.execute("PRAGMA application_id").fetchone()[0]
            or db.execute("PRAGMA user_version").fetchone()[0]
            or db.execute("SELECT 1 FROM sqlite_schema LIMIT 1").fetchone()
        ):
            raise ValueError("state database is already initialized or not empty")
        for statement in _SCHEMA:
            db.execute(statement)
        db.execute(f"PRAGMA application_id = {_APPLICATION_ID}")
        db.execute("PRAGMA user_version = 1")
        db.execute("INSERT INTO job VALUES (1, ?, 'pending', ?, 0)", (json.dumps(plan), plan["budget"]))
        db.executemany(
            "INSERT INTO tasks (id, status, score, effort) VALUES (?, 'pending', ?, ?)",
            ((task["id"], *recommendation(task["ratings"])) for task in plan["tasks"]),
        )
        db.executemany("INSERT INTO workers (id) VALUES (?)", ((w["id"],) for w in plan["workers"]))


def _job(db):
    if (
        db.execute("PRAGMA application_id").fetchone()[0] != _APPLICATION_ID
        or db.execute("PRAGMA user_version").fetchone()[0] != 1
    ):
        raise ValueError("not a supported V3.1 runtime state database")
    return db.execute("SELECT * FROM job WHERE id = 1").fetchone()


def _snapshot(db):
    with db:
        db.execute("BEGIN")
        job = _job(db)
        plan = json.loads(job["plan"])
        tasks = {row["id"]: dict(row) for row in db.execute("SELECT * FROM tasks")}
        circuits = {row["id"]: dict(row) for row in db.execute("SELECT * FROM workers")}
        attempts = [dict(row) for row in db.execute("SELECT * FROM attempts ORDER BY id")]

    now = time.time()
    workers = []
    for worker in plan["workers"]:
        circuit = circuits[worker["id"]]
        until = circuit["cooldown_until"]
        health = "ready" if until is None else ("cooldown" if until > now else "probe_ready")
        workers.append({**worker, **circuit, "status": health})
    models = {worker["id"]: worker["model"] for worker in workers}
    for attempt in attempts:
        attempt["model"] = models[attempt["worker"]]
        attempt["probe"] = bool(attempt["probe"])
        attempt["replay_safe"] = bool(attempt["replay_safe"])
    return {
        "status": job["status"],
        "budget": job["budget"],
        "spent": job["spent"],
        "tasks": [{**tasks[task["id"]], "role": task["role"]} for task in plan["tasks"]],
        "workers": workers,
        "attempts": attempts,
    }


def _set_task(db, task, status, reason=None, output=None):
    db.execute(
        "UPDATE tasks SET status = ?, reason = ?, output = ? WHERE id = ?",
        (status, reason, output, task),
    )
    return status


def _set_attempt(db, attempt, status, reason=None):
    db.execute("UPDATE attempts SET status = ?, reason = ? WHERE id = ?", (status, reason, attempt))


def _precharge(db, task, worker, probe, replay_safe, cooldown):
    with db:
        debit = db.execute(
            "UPDATE job SET spent = spent + ? WHERE id = 1 AND spent <= budget - ?",
            (worker["cost"], worker["cost"]),
        )
        if debit.rowcount != 1:
            raise RuntimeError("attempt debit exceeds remaining budget")
        attempt = db.execute(
            """INSERT INTO attempts (task, worker, cost, status, probe, replay_safe)
               VALUES (?, ?, ?, 'running', ?, ?)""",
            (task, worker["id"], worker["cost"], probe, replay_safe),
        ).lastrowid
        _set_task(db, task, "running")
        if probe:
            # Reserve one probe per cooldown window even if this process dies mid-probe.
            db.execute(
                "UPDATE workers SET cooldown_until = ? WHERE id = ?",
                (time.time() + cooldown, worker["id"]),
            )
    return attempt


def _invoke(db, task, worker, adapter, probe, plan):
    task_id = task["id"]
    worker_id = worker["id"]
    cooldown = plan["cooldown_seconds"]
    attempt = _precharge(db, task_id, worker, probe, adapter.replay_safe, cooldown)
    try:
        output = adapter.run(task["input"])
        if not isinstance(output, str):
            raise TypeError("adapter must return text")
        output.encode("utf-8")
    except TransientFailure:
        with db:
            db.execute(
                """UPDATE workers SET failure_count = failure_count + 1,
                   cooldown_until = CASE WHEN failure_count + 1 >= ? THEN ? ELSE NULL END
                   WHERE id = ?""",
                (plan["failure_threshold"], time.time() + cooldown, worker_id),
            )
            _set_attempt(db, attempt, "transient_failure", "transient_failure")
            return _set_task(db, task_id, "pending", "transient_failure")
    except Exception:
        with db:
            _set_attempt(db, attempt, "adapter_error", "adapter_error")
            return _set_task(db, task_id, "failed", "adapter_error")

    with db:
        db.execute(
            "UPDATE workers SET failure_count = 0, cooldown_until = NULL WHERE id = ?", (worker_id,),
        )
        if task["expect"] not in output:
            _set_attempt(db, attempt, "gate_failed", "quality_gate_failed")
            return _set_task(db, task_id, "failed", "quality_gate_failed")
        _set_attempt(db, attempt, "completed")
        return _set_task(db, task_id, "completed", output=output)


def _dispatch(db, task, workers, registry, plan):
    matches = [worker for worker in workers if task["role"] in worker["roles"]]
    tried = {
        row["worker"]: row["status"]
        for row in db.execute("SELECT worker, status FROM attempts WHERE task = ?", (task["id"],))
    }
    choices = [worker for worker in matches if worker["id"] not in tried]
    reason = "routes_exhausted" if matches else "no_route"
    if choices and "interrupted" in tried.values():
        choices = [worker for worker in choices if registry[worker["handler"]].replay_safe]
        if not choices:
            reason = "no_replay_safe_route"

    while choices:
        remaining = db.execute("SELECT budget - spent FROM job WHERE id = 1").fetchone()[0]
        affordable = [worker for worker in choices if worker["cost"] <= remaining]
        if not affordable:
            reason = "budget_exhausted"
            break
        deadlines = {row["id"]: row["cooldown_until"] for row in db.execute("SELECT * FROM workers")}
        now = time.time()
        ready = [
            worker for worker in affordable
            if deadlines[worker["id"]] is None or deadlines[worker["id"]] <= now
        ]
        if not ready:
            reason = "cooldown"
            break
        worker = ready[0]
        probe = deadlines[worker["id"]] is not None
        result = _invoke(db, task, worker, registry[worker["handler"]], probe, plan)
        if result != "pending":
            return result
        choices.remove(worker)

    with db:
        return _set_task(db, task["id"], "waiting" if reason == "cooldown" else "failed", reason)


def _recover(db, workers, registry):
    with db:
        db.execute("UPDATE job SET status = 'running' WHERE id = 1")
        interrupted = db.execute("SELECT * FROM attempts WHERE status = 'running'").fetchall()
        for attempt in interrupted:
            _set_attempt(db, attempt["id"], "interrupted", "interrupted")
            adapter = registry[workers[attempt["worker"]]["handler"]]
            if attempt["replay_safe"] and adapter.replay_safe:
                _set_task(db, attempt["task"], "pending", "interrupted")
            else:
                _set_task(db, attempt["task"], "failed", "interrupted_non_replay_safe")


def _run(db, plan, registry):
    workers = sorted(plan["workers"], key=lambda worker: (worker["cost"], worker["id"]))
    _recover(db, {worker["id"]: worker for worker in workers}, registry)
    states = {row["id"]: row["status"] for row in db.execute("SELECT id, status FROM tasks")}
    for task in ordered_tasks(plan["tasks"]):
        task_id = task["id"]
        if states[task_id] not in ("pending", "waiting"):
            continue
        requirements = [states[dependency] for dependency in task["requires"]]
        if any(value in ("blocked", "failed") for value in requirements):
            with db:
                states[task_id] = _set_task(db, task_id, "blocked", "dependency_failed")
        elif all(value == "completed" for value in requirements):
            states[task_id] = _dispatch(db, task, workers, registry, plan)

    if any(value in ("pending", "waiting") for value in states.values()):
        outcome = "waiting"
    elif all(value == "completed" for value in states.values()):
        outcome = "completed"
    else:
        outcome = "failed"
    with db:
        db.execute("UPDATE job SET status = ? WHERE id = 1", (outcome,))
    return _snapshot(db)


def _launch(path, report):
    if os.name == "nt":
        detach = {"creationflags": subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP}
    else:
        detach = {"start_new_session": True}
    child = subprocess.Popen(
        [sys.executable, "-B", "-m", "runtime", "resume", "--state", str(path)],
        cwd=Path(__file__).resolve().parents[1],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        **detach,
    )
    return {**report, "pid": child.pid}


def _registry(adapters, background):
    if adapters and background:
        raise ValueError("background execution only supports the built-in adapters")
    return adapter_registry(adapters)


def start(plan, state, *, adapters=None, background=False):
    """Initialize a state DB and execute a plan dict with local adapters."""
    registry = _registry(adapters, background)
    plan = validate_plan(plan, registry)
    path = Path(state).resolve()
    with _lease(path), _connect(path, "rwc") as db:
        _initialize(db, plan)
        if not background:
            return _run(db, plan, registry)
        report = _snapshot(db)
    return _launch(path, report)


def resume(state, *, adapters=None, background=False):
    """Continue a state DB, preserving verified output and all prior debits."""
    registry = _registry(adapters, background)
    path = Path(state).resolve()
    with _connect(path) as db, _lease(path):
        job = _job(db)
        if job["status"] in ("completed", "failed"):
            return _snapshot(db)
        plan = json.loads(job["plan"])
        authorize_workers(plan, registry)
        if not background:
            return _run(db, plan, registry)
        report = _snapshot(db)
    return _launch(path, report)


def status(state):
    """Read a consistent JSON-serializable snapshot without taking the runner lease."""
    with _connect(Path(state).resolve()) as db:
        return _snapshot(db)
