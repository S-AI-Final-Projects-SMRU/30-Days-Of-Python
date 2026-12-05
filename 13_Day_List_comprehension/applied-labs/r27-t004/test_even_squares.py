"""Tests for R27-T004: even -> square mapping and its input/output invariant."""

import unittest

from example import EXPECTED, even_squares, invariant_holds, run_operations


class TestContract(unittest.TestCase):
    def test_expected_fixture(self):
        for case in EXPECTED:
            with self.subTest(input=case["input"]):
                self.assertEqual(even_squares(case["input"]), case["output"])

    def test_mixed_input(self):
        self.assertEqual(even_squares([-2, -1, 0, 1, 2]), {-2: 4, 0: 0, 2: 4})

    def test_odd_only_gives_empty_dict(self):
        self.assertEqual(even_squares([1, 3, 5]), {})
        self.assertEqual(even_squares([]), {})

    def test_input_is_not_modified(self):
        numbers = [-2, -1, 0, 1, 2]
        copy = list(numbers)
        result = even_squares(numbers)
        self.assertEqual(numbers, copy)
        result[100] = 0  # changing the output must not touch the input
        self.assertEqual(numbers, copy)


class TestInvariant(unittest.TestCase):
    def test_invariant_holds_on_fixture(self):
        for case in EXPECTED:
            with self.subTest(input=case["input"]):
                self.assertTrue(invariant_holds(case["input"], even_squares(case["input"])))

    def test_invariant_rejects_wrong_mappings(self):
        numbers = [-2, -1, 0, 1, 2]
        self.assertFalse(invariant_holds(numbers, {-2: 4, 0: 0}))              # missing key
        self.assertFalse(invariant_holds(numbers, {-2: 4, 0: 0, 2: 4, 1: 1}))  # odd key
        self.assertFalse(invariant_holds(numbers, {-2: -4, 0: 0, 2: 4}))       # wrong square

    def test_invariant_holds_after_every_operation(self):
        start = [-2, -1, 0, 1, 2]
        steps = [("append", 4), ("remove", -2), ("append", 7), ("remove", 0)]
        snapshots = run_operations(start, steps)

        self.assertEqual(len(snapshots), len(steps))
        for snap in snapshots:
            with self.subTest(step=snap["step"]):
                self.assertTrue(snap["invariant"])
                self.assertEqual(snap["mapping"], even_squares(snap["state"]))

        self.assertEqual([s["mapping"] for s in snapshots], [
            {-2: 4, 0: 0, 2: 4, 4: 16},
            {0: 0, 2: 4, 4: 16},
            {0: 0, 2: 4, 4: 16},
            {2: 4, 4: 16},
        ])
        self.assertEqual(start, [-2, -1, 0, 1, 2])  # starting list untouched

    def test_unknown_operation_is_rejected(self):
        with self.assertRaises(ValueError):
            run_operations([1], [("pop", 1)])


if __name__ == "__main__":
    unittest.main()
