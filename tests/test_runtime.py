import json
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from runtime import Adapter, resume, start, status


ROOT = Path(__file__).resolve().parents[1]


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.database = Path(self.temp.name) / "run.db"
        self.plan = json.loads((ROOT / "examples/runtime-plan.json").read_text(encoding="utf-8"))

    def test_role_routing_fallback_and_checkpoint(self):
        result = start(self.plan, self.database)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["spent"], 6)
        self.assertEqual(
            [(a["worker"], a["status"]) for a in result["attempts"]],
            [
                ("worker-unavailable", "transient_failure"),
                ("worker-text", "completed"),
                ("reviewer-1", "completed"),
            ],
        )
        self.assertEqual(result["tasks"][0]["score"], 36)
        self.assertEqual(result["tasks"][0]["effort"], "low")
        self.assertEqual(resume(self.database), status(self.database))
        self.assertEqual(status(self.database)["spent"], 6)

    def test_budget_prevents_the_next_debit(self):
        self.plan["budget"] = 3
        result = start(self.plan, self.database)
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["spent"], 3)
        self.assertEqual(result["tasks"][1]["reason"], "budget_exhausted")
        self.assertEqual(len(result["attempts"]), 2)

    def test_quality_gate_blocks_dependents(self):
        self.plan["tasks"][0]["expect"] = "missing from supplied input"
        result = start(self.plan, self.database)
        self.assertEqual(result["tasks"][0]["reason"], "quality_gate_failed")
        self.assertIsNone(result["tasks"][0]["output"])
        self.assertEqual(result["tasks"][1]["status"], "blocked")
        self.assertEqual(len(result["attempts"]), 2)

    def test_cooldown_blocks_until_a_probe_is_available(self):
        self.plan["workers"] = [self.plan["workers"][1]]
        self.plan["tasks"][1]["role"] = "draft"
        self.plan["tasks"][1]["requires"] = []
        self.plan["cooldown_seconds"] = 300
        result = start(self.plan, self.database)
        self.assertEqual(result["status"], "waiting")
        self.assertEqual(result["tasks"][1]["reason"], "cooldown")
        self.assertEqual(len(resume(self.database)["attempts"]), 1)

        with closing(sqlite3.connect(self.database)) as connection, connection:
            connection.execute("UPDATE workers SET cooldown_until = 0")
        result = resume(self.database)
        self.assertEqual(result["status"], "failed")
        self.assertTrue(result["attempts"][1]["probe"])

    def test_resume_preserves_completed_tasks_and_interrupted_debits(self):
        def interrupted(_input):
            raise SystemExit(17)

        self.plan["workers"][2]["handler"] = "interrupt"
        self.plan["workers"].append({
            "id": "reviewer-backup",
            "roles": ["reviewer"],
            "model": "local-review-backup",
            "cost": 4,
            "handler": "text",
        })
        adapters = {"interrupt": Adapter(interrupted, replay_safe=True)}
        with self.assertRaises(SystemExit):
            start(self.plan, self.database, adapters=adapters)

        checkpoint = status(self.database)
        self.assertEqual(checkpoint["tasks"][0]["status"], "completed")
        self.assertEqual(checkpoint["spent"], 6)
        result = resume(self.database, adapters=adapters)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(result["spent"], 10)
        self.assertEqual(result["attempts"][2]["status"], "interrupted")
        self.assertEqual(result["attempts"][3]["worker"], "reviewer-backup")
        self.assertEqual(result["attempts"][:2], checkpoint["attempts"][:2])

    def test_plan_rejects_a_missing_quality_gate(self):
        self.plan["tasks"][0]["expect"] = ""
        with self.assertRaisesRegex(ValueError, "expect"):
            start(self.plan, self.database)
        self.assertFalse(self.database.exists())


if __name__ == "__main__":
    unittest.main()
