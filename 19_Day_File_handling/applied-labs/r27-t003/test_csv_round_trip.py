"""Tests for R27-T003: CSV round trip compared against an independent reference."""

import csv
import tempfile
import unittest
from pathlib import Path

from example import EXPECTED_TABLE, read_records, reference_csv_text, write_records


class CsvRoundTripTest(unittest.TestCase):
    def setUp(self):
        self._folder = tempfile.TemporaryDirectory()
        self.path = Path(self._folder.name) / "people.csv"

    def tearDown(self):
        self._folder.cleanup()

    def file_text(self):
        with open(self.path, encoding="utf-8", newline="") as file:
            return file.read()

    def test_ada_jr_survives_write_and_read(self):
        records = [{"name": "Ada, Jr.", "score": 7}]
        write_records(self.path, records)
        self.assertEqual(read_records(self.path), records)

    def test_empty_data_produces_only_the_header(self):
        write_records(self.path, [])
        self.assertEqual(self.file_text(), "name,score\r\n")
        self.assertEqual(read_records(self.path), [])

    def test_written_file_matches_expected_table(self):
        for row in EXPECTED_TABLE:
            with self.subTest(case=row["case"]):
                write_records(self.path, row["records"])
                self.assertEqual(self.file_text(), row["file_text"])

    def test_written_file_matches_reference_implementation(self):
        samples = [
            [{"name": "Ada, Jr.", "score": 7}],
            [],
            [{"name": "Grace", "score": 9}, {"name": 'Say "hi"', "score": 0}],
        ]
        for records in samples:
            with self.subTest(records=records):
                write_records(self.path, records)
                self.assertEqual(self.file_text(), reference_csv_text(records))

    def test_reference_agrees_with_expected_table(self):
        # The table and the reference are both independent of the csv module,
        # so checking them against each other guards against a mistake in either.
        for row in EXPECTED_TABLE:
            with self.subTest(case=row["case"]):
                self.assertEqual(reference_csv_text(row["records"]), row["file_text"])

    def test_comma_name_is_one_field_and_file_is_utf8(self):
        write_records(self.path, [{"name": "Ada, Jr.", "score": 7}, {"name": "Zoë", "score": 5}])
        with open(self.path, encoding="utf-8", newline="") as file:
            rows = list(csv.reader(file))
        self.assertEqual(rows[1], ["Ada, Jr.", "7"])
        self.assertEqual(len(rows[1]), 2)
        self.assertEqual(read_records(self.path)[1]["name"], "Zoë")
        self.assertIn("Zoë".encode("utf-8"), self.path.read_bytes())


if __name__ == "__main__":
    unittest.main()
