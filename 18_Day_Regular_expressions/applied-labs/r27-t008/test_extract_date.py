"""Tests for R27-T008: regex finds the token, datetime validates it, scanner recovers."""

import subprocess
import sys
import unittest
from pathlib import Path

from example import SESSION, DateScanner, extract_date, find_token

HERE = Path(__file__).resolve().parent

FIXTURE = [
    ("Leap day 2024-02-29 works", "ok", "2024-02-29"),
    ("Invoice dated 2023-02-29 is overdue", "invalid", None),
    ("No date in this line", "empty", None),
    ("2024-13-01", "invalid", None),        # month 13
    ("due 2024-04-31", "invalid", None),    # April has 30 days
    ("2000-02-29", "ok", "2000-02-29"),     # divisible by 400 -> leap year
    ("1900-02-29", "invalid", None),        # divisible by 100 only -> not leap
    ("id 12024-02-29", "empty", None),      # 5 digits: not a YYYY token
]


class TestContract(unittest.TestCase):
    def test_leap_day_2024_accepted(self):
        self.assertEqual(extract_date("2024-02-29"), {"status": "ok", "date": "2024-02-29"})

    def test_2023_02_29_matches_pattern_but_is_rejected(self):
        self.assertEqual(find_token("2023-02-29"), {"year": "2023", "month": "02", "day": "29"})
        result = extract_date("2023-02-29")
        self.assertEqual(result["status"], "invalid")
        self.assertIsNone(result["date"])
        self.assertEqual(result["token"], "2023-02-29")

    def test_text_without_token_gives_no_result(self):
        self.assertIsNone(find_token("no date here"))
        self.assertEqual(extract_date("no date here"), {"status": "empty", "date": None})

    def test_every_fixture_case(self):
        for text, status, value in FIXTURE:
            with self.subTest(text=text):
                result = extract_date(text)
                self.assertEqual(result["status"], status)
                self.assertEqual(result["date"], value)


class TestRecovery(unittest.TestCase):
    def test_error_then_empty_then_recovery_in_same_scanner(self):
        scanner = DateScanner()
        statuses = [scanner.process(text)["status"] for text in SESSION]
        self.assertEqual(statuses, ["invalid", "empty", "ok"])
        self.assertEqual(scanner.last_valid, "2024-02-29")
        self.assertEqual(len(scanner.history), 3)

    def test_last_valid_survives_later_errors(self):
        scanner = DateScanner()
        scanner.process("2024-02-29")
        scanner.process("2023-02-29")
        scanner.process("nothing")
        self.assertEqual(scanner.last_valid, "2024-02-29")
        self.assertEqual(scanner.process("2000-02-29")["status"], "ok")
        self.assertEqual(scanner.last_valid, "2000-02-29")

    def test_example_runs_in_fresh_process(self):
        out = subprocess.run(
            [sys.executable, str(HERE / "example.py")], capture_output=True, text=True, check=True
        ).stdout.splitlines()
        self.assertIn("'invalid'", out[0])
        self.assertIn("'empty'", out[1])
        self.assertIn("'ok'", out[2])
        self.assertEqual(out[3], "last valid date after recovery: 2024-02-29")


if __name__ == "__main__":
    unittest.main()
