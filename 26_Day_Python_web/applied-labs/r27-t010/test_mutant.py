"""Regression guard for R27-T010: a focused test must kill a one-line mutant.

The mutant is created only in memory for the test and is never saved.
"""

import types
import unittest
from pathlib import Path

import example

HERE = Path(__file__).resolve().parent

DECISIVE = "if not is_number(data[name]):  # DECISIVE CONDITION"
MUTANT = "if data[name] is None:  # mutant: accepts strings and booleans"


def rejects_non_numbers(module) -> bool:
    """Focused test: strings and booleans must both be rejected with 400."""
    for body in ('{"a": "2", "b": 3}', '{"a": true, "b": 3}'):
        try:
            status, _ = module.handle_add(body)
        except Exception:
            return False  # crashing instead of returning 400 is also a failure
        if status != 400:
            return False
    return True


def build_mutant() -> types.ModuleType:
    """Load a temporary copy of example.py with exactly one line changed."""
    source = (HERE / "example.py").read_text(encoding="utf-8")
    mutated = source.replace(DECISIVE, MUTANT)
    changed = [
        (old, new)
        for old, new in zip(source.splitlines(), mutated.splitlines())
        if old != new
    ]
    assert len(changed) == 1, f"expected a one-line mutant, got {len(changed)} changes"
    module = types.ModuleType("example_mutant")
    exec(compile(mutated, "example_mutant.py", "exec"), module.__dict__)
    return module


class TestDecisiveConditionMutant(unittest.TestCase):
    def test_decisive_condition_is_present_once(self):
        source = (HERE / "example.py").read_text(encoding="utf-8")
        self.assertEqual(source.count(DECISIVE), 1)

    def test_focused_test_passes_on_correct_code(self):
        self.assertTrue(rejects_non_numbers(example))

    def test_focused_test_fails_on_mutant(self):
        mutant = build_mutant()
        self.assertFalse(rejects_non_numbers(mutant))
        # The mutant still looks fine on the happy path, which is why a focused test is needed.
        self.assertEqual(mutant.handle_add('{"a": 2, "b": 3}'), (200, {"sum": 5}))
        self.assertEqual(mutant.handle_add('{"a": true, "b": 3}'), (200, {"sum": 4}))
        with self.assertRaises(TypeError):
            mutant.handle_add('{"a": "2", "b": 3}')


if __name__ == "__main__":
    unittest.main()
