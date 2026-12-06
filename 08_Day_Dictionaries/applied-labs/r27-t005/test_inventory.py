"""Tests for R27-T005: signed stock changes with injected, repeatable fixtures."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from example import (
    FIXTURE,
    FixedClock,
    InventoryService,
    JsonFileStorage,
    NegativeStockError,
    apply_changes,
    run_scenario,
)

HERE = Path(__file__).resolve().parent


class TestApplyChanges(unittest.TestCase):
    def test_contract_result(self):
        self.assertEqual(apply_changes({"tea": 3}, {"tea": -2, "coffee": 4}), {"tea": 1, "coffee": 4})
        self.assertEqual(
            apply_changes(FIXTURE["start"], FIXTURE["changes"][0]), FIXTURE["expected_after_first"]
        )

    def test_negative_change_raises_and_original_unchanged(self):
        stock = {"tea": 3}
        with self.assertRaises(NegativeStockError):
            apply_changes(stock, {"tea": -4})
        self.assertEqual(stock, {"tea": 3})

    def test_success_does_not_modify_original(self):
        stock = {"tea": 3}
        apply_changes(stock, {"tea": -2, "coffee": 4})
        self.assertEqual(stock, {"tea": 3})

    def test_new_item_cannot_start_negative_and_zero_is_allowed(self):
        with self.assertRaises(NegativeStockError):
            apply_changes({"tea": 3}, {"milk": -1})
        self.assertEqual(apply_changes({"tea": 3}, {"tea": -3}), {"tea": 0})


class TestInjectedDependencies(unittest.TestCase):
    def setUp(self):
        self._folder = tempfile.TemporaryDirectory()
        self.storage = JsonFileStorage(Path(self._folder.name) / "stock.json")
        self.storage.save({"tea": 3})
        self.events = []
        self.service = InventoryService(self.storage, FixedClock(), self.events)

    def tearDown(self):
        self._folder.cleanup()

    def test_applied_change_is_saved_and_recorded(self):
        self.service.apply({"tea": -2, "coffee": 4})
        self.assertEqual(self.storage.load(), {"tea": 1, "coffee": 4})
        self.assertEqual(self.events, [
            {"time": "2026-01-01T00:00:00", "type": "applied", "changes": {"tea": -2, "coffee": 4}},
        ])

    def test_rejected_change_leaves_storage_unchanged(self):
        with self.assertRaises(NegativeStockError):
            self.service.apply({"tea": -4})
        self.assertEqual(self.storage.load(), {"tea": 3})
        self.assertEqual(self.events[0]["type"], "rejected")
        self.assertEqual(self.events[0]["time"], "2026-01-01T00:00:00")


class TestIsolatedRunsAgree(unittest.TestCase):
    def test_two_isolated_folders_agree(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            run_a = run_scenario(first)
            run_b = run_scenario(second)
        self.assertEqual(run_a, run_b)
        self.assertEqual(run_a["final_stock"], {"tea": 1, "coffee": 4})
        self.assertEqual([e["type"] for e in run_a["events"]], ["applied", "rejected"])

    def test_two_fresh_processes_agree(self):
        outputs = [
            subprocess.run(
                [sys.executable, str(HERE / "example.py")],
                capture_output=True, text=True, check=True,
            ).stdout
            for _ in range(2)
        ]
        self.assertEqual(outputs[0], outputs[1])
        self.assertIn("two isolated runs agree: True", outputs[0])


if __name__ == "__main__":
    unittest.main()
