"""Tests for R27-T010: every expected result of the pure handler."""

import subprocess
import sys
import unittest
from pathlib import Path

from example import handle_add, is_number

HERE = Path(__file__).resolve().parent

FIXTURE = [
    ('{"a": 2, "b": 3}', 200, {"sum": 5}),
    ('{"a": 2}', 400, {"error": "missing field: b"}),
    ('{"b": 3}', 400, {"error": "missing field: a"}),
    ('{"a": "2", "b": 3}', 400, {"error": "a must be a number"}),
    ('{"a": 2, "b": "3"}', 400, {"error": "b must be a number"}),
    ('{"a": true, "b": 3}', 400, {"error": "a must be a number"}),
    ('{"a": null, "b": 3}', 400, {"error": "a must be a number"}),
    ("not json", 400, {"error": "body must be valid JSON"}),
    ("[2, 3]", 400, {"error": "body must be a JSON object"}),
    ('{"a": -1.5, "b": 2}', 200, {"sum": 0.5}),
]


class TestContract(unittest.TestCase):
    def test_contract(self):
        self.assertEqual(handle_add('{"a": 2, "b": 3}'), (200, {"sum": 5}))
        self.assertEqual(handle_add('{"a": 2}')[0], 400)
        self.assertEqual(handle_add('{"a": "2", "b": 3}')[0], 400)

    def test_every_fixture_case(self):
        for body, status, payload in FIXTURE:
            with self.subTest(body=body):
                self.assertEqual(handle_add(body), (status, payload))

    def test_is_number(self):
        self.assertTrue(is_number(2))
        self.assertTrue(is_number(2.5))
        for value in ("2", True, None, [2]):
            with self.subTest(value=value):
                self.assertFalse(is_number(value))

    def test_example_runs_in_fresh_process(self):
        out = subprocess.run(
            [sys.executable, str(HERE / "example.py")], capture_output=True, text=True, check=True
        ).stdout
        self.assertIn("(200, {'sum': 5})", out)
        self.assertIn("(400, {'error': 'a must be a number'})", out)


if __name__ == "__main__":
    unittest.main()
