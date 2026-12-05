# R27-T003: CSV Round Trip (reference comparison lab)

Added applied lab for Day 19 (`19_Day_File_handling`). It is not one of the original numbered exercises.

## What it does

- `write_records(path, records)` writes UTF-8 CSV with `csv.DictWriter` (header + rows).
- `read_records(path)` reads it back with `csv.DictReader` and turns `score` back into an `int`.
- A name with a comma, `"Ada, Jr."`, is quoted in the file, so it stays one field and doesn't split into two columns.

Both functions open the file with `newline=""`, as the `csv` docs recommend. Without it, line endings and quoted fields can be handled incorrectly.

## Reference comparison

The csv-based code is checked against two things that don't use it:

1. **Expected-result table** (`EXPECTED_TABLE`), which gives the exact file text for each input.
2. **Simpler reference implementation** (`reference_csv_text`), which builds the CSV text by hand: wrap a field in quotes if it contains `,`, `"` or a newline, and double any `"` inside it.

| Input records | Expected file text | Read back |
| :--- | :--- | :--- |
| `[{"name": "Ada, Jr.", "score": 7}]` | `name,score\r\n"Ada, Jr.",7\r\n` | `[{"name": "Ada, Jr.", "score": 7}]` |
| `[]` (empty data) | `name,score\r\n` (header only) | `[]` |

## Run

```bash
python3 19_Day_File_handling/applied-labs/r27-t003/example.py
python3 -m unittest discover -s 19_Day_File_handling/applied-labs/r27-t003 -p "test_*.py"
```

All files are written to a temporary folder, so nothing is left in the repo.
