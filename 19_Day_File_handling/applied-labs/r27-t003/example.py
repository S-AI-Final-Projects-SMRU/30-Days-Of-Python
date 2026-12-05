"""CSV round trip with csv.DictWriter / csv.DictReader (R27-T003, Day 19).

write_records() saves a list of dicts as a UTF-8 CSV file and read_records()
loads it back. A value that contains a comma, such as "Ada, Jr.", is quoted by
the csv module so it stays one field.

The contribution focus is a comparison against an independent reference:
reference_csv_text() builds the expected file text by hand (no csv module),
and EXPECTED_TABLE lists the exact expected results, so the csv-based code is
checked against something that does not reuse it.
"""

from __future__ import annotations

import csv
from pathlib import Path

FIELDNAMES = ["name", "score"]

# Independent expected-result table: input records -> exact file text.
# csv.DictWriter ends every row with "\r\n" by default.
EXPECTED_TABLE = [
    {
        "case": "comma inside a quoted name",
        "records": [{"name": "Ada, Jr.", "score": 7}],
        "file_text": 'name,score\r\n"Ada, Jr.",7\r\n',
    },
    {
        "case": "empty data writes only the header",
        "records": [],
        "file_text": "name,score\r\n",
    },
]


def write_records(path: str | Path, records: list[dict], fieldnames=FIELDNAMES) -> None:
    """Write records as UTF-8 CSV with a header row."""
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)


def read_records(path: str | Path) -> list[dict]:
    """Read records back; score is converted from text to int."""
    with open(path, encoding="utf-8", newline="") as file:
        return [
            {"name": row["name"], "score": int(row["score"])}
            for row in csv.DictReader(file)
        ]


def reference_csv_text(records: list[dict], fieldnames=FIELDNAMES) -> str:
    """Simpler reference: build CSV text by hand, without the csv module.

    Rule: a field containing a comma, a double quote or a newline is wrapped in
    double quotes, and any double quote inside it is doubled.
    """

    def quote(value) -> str:
        text = str(value)
        if any(ch in text for ch in ',"\r\n'):
            return '"' + text.replace('"', '""') + '"'
        return text

    lines = [",".join(fieldnames)]
    lines += [",".join(quote(record[name]) for name in fieldnames) for record in records]
    return "".join(line + "\r\n" for line in lines)


if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as folder:
        for row in EXPECTED_TABLE:
            path = Path(folder) / "people.csv"
            write_records(path, row["records"])
            with open(path, encoding="utf-8", newline="") as file:
                text = file.read()
            print(f"Case: {row['case']}")
            print("  written file:     ", repr(text))
            print("  reference matches:", text == reference_csv_text(row["records"]) == row["file_text"])
            print("  read back:        ", read_records(path))
