"""Tests for R27-T007: the pure handler, its trace and the README example."""

import contextlib
import io
import re
import subprocess
import sys
import unittest
from pathlib import Path

from example import add_with_trace, handle_add

HERE = Path(__file__).resolve().parent

FIXTURE = [
    ('{"a": 2, "b": 3}', 200, {"sum": 5}),
    ('{"a": 2}', 400, {"error": "missing field: b"}),
    ('{"a": "2", "b": 3}', 400, {"error": "a must be a number"}),
    ('{"a": 2, "b": "3"}', 400, {"error": "b must be a number"}),
    ('{"a": true, "b": 3}', 400, {"error": "a must be a number"}),
    ("not json", 400, {"error": "body must be valid JSON"}),
    ("[2, 3]", 400, {"error": "body must be a JSON object"}),
    ('{"a": 1.5, "b": -0.5}', 200, {"sum": 1.0}),
]


class TestPureHandler(unittest.TestCase):
    def test_contract(self):
        self.assertEqual(handle_add('{"a": 2, "b": 3}'), (200, {"sum": 5}))
        self.assertEqual(handle_add('{"a": 2}')[0], 400)
        self.assertEqual(handle_add('{"a": "2", "b": 3}')[0], 400)

    def test_every_fixture_case(self):
        for body, status, payload in FIXTURE:
            with self.subTest(body=body):
                self.assertEqual(handle_add(body), (status, payload))


class TestWorkedTrace(unittest.TestCase):
    def test_success_trace_goes_through_every_stage(self):
        status, payload, trace = add_with_trace('{"a": 2, "b": 3}')
        self.assertEqual([stage for stage, _ in trace], ["input", "parsed", "validated", "sum", "output"])
        self.assertEqual(dict(trace)["validated"], (2, 3))
        self.assertEqual(dict(trace)["output"], (200, {"sum": 5}))

    def test_rejected_trace_stops_before_sum(self):
        _, _, trace = add_with_trace('{"a": 2}')
        self.assertEqual([stage for stage, _ in trace], ["input", "parsed", "output"])


class TestPublishedExampleIsExecutable(unittest.TestCase):
    def test_readme_worked_example_output_matches(self):
        readme = (HERE / "README.md").read_text(encoding="utf-8")
        match = re.search(
            r"<!-- worked-example -->\s*```python\n(.*?)```\s*```text\n(.*?)```", readme, re.S
        )
        self.assertIsNotNone(match, "worked example block not found in README")
        code, expected = match.groups()
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            exec(code, {"__name__": "readme_example"})
        self.assertEqual(buffer.getvalue(), expected)

    def test_example_runs_in_fresh_process(self):
        out = subprocess.run(
            [sys.executable, str(HERE / "example.py")], capture_output=True, text=True, check=True
        ).stdout
        self.assertIn("(200, {'sum': 5})", out)
        self.assertIn("(400, {'error': 'missing field: b'})", out)


if __name__ == "__main__":
    unittest.main()
