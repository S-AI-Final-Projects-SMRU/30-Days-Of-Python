"""Tests for R27-T009: point translation, immutability and the input-scale experiment."""

import subprocess
import sys
import unittest
from pathlib import Path

from example import SIZES, AddCounter, make_points, scale_experiment, translate

HERE = Path(__file__).resolve().parent

FIXTURE = [
    (((1, 2), (3, 4)), (2, -1), ((3, 1), (5, 3))),
    ((), (5, 5), ()),
    (((0, 0),), (0, 0), ((0, 0),)),
    (((-1, -1), (10, 0)), (-3, 4), ((-4, 3), (7, 4))),
]


class TestContract(unittest.TestCase):
    def test_contract_example(self):
        self.assertEqual(translate(((1, 2), (3, 4)), 2, -1), ((3, 1), (5, 3)))

    def test_every_fixture_case(self):
        for points, (dx, dy), expected in FIXTURE:
            with self.subTest(points=points, shift=(dx, dy)):
                self.assertEqual(translate(points, dx, dy), expected)

    def test_input_unchanged_and_result_is_new_tuples(self):
        points = ((1, 2), (3, 4))
        result = translate(points, 2, -1)
        self.assertEqual(points, ((1, 2), (3, 4)))
        self.assertIsInstance(result, tuple)
        self.assertTrue(all(isinstance(p, tuple) for p in result))
        self.assertIsNot(result, points)


class TestInputScale(unittest.TestCase):
    def test_three_bounded_sizes_are_correct_and_counted(self):
        report = scale_experiment()
        self.assertEqual([row["points"] for row in report], list(SIZES))
        for row in report:
            with self.subTest(points=row["points"]):
                self.assertTrue(row["correct"])
                self.assertTrue(row["input_unchanged"])
                self.assertEqual(row["additions"], 2 * row["points"])

    def test_operation_count_grows_linearly(self):
        counts = []
        for n in SIZES:
            counter = AddCounter()
            translate(make_points(n), 2, -1, counter)
            counts.append(counter.additions)
        self.assertEqual(counts, [2, 200, 20_000])
        # 100x more points -> exactly 100x more additions, at each step
        self.assertEqual(counts[1] // counts[0], 100)
        self.assertEqual(counts[2] // counts[1], 100)

    def test_empty_input_does_no_work(self):
        counter = AddCounter()
        self.assertEqual(translate((), 2, -1, counter), ())
        self.assertEqual(counter.additions, 0)

    def test_example_runs_in_fresh_process(self):
        out = subprocess.run(
            [sys.executable, str(HERE / "example.py")], capture_output=True, text=True, check=True
        ).stdout
        self.assertIn("= ((3, 1), (5, 3))", out)
        self.assertIn("20000", out)
        self.assertNotIn("False", out)


if __name__ == "__main__":
    unittest.main()
