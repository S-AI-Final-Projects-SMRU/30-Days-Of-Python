# Verification Evidence: R27-T003

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library)

## Commands

```bash
python3 19_Day_File_handling/applied-labs/r27-t003/example.py
python3 -m unittest discover -s 19_Day_File_handling/applied-labs/r27-t003 -p "test_*.py" -v
./work/R27-T003/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Round trip | `[{"name": "Ada, Jr.", "score": 7}]` | File `name,score\r\n"Ada, Jr.",7\r\n`; read back equals input | Same text; `[{'name': 'Ada, Jr.', 'score': 7}]` | Pass |
| Empty data | `[]` | File `name,score\r\n` (header only); read back `[]` | `'name,score\r\n'`; `[]` | Pass |
| Reference comparison | Expected table + `reference_csv_text()` (no csv module) | csv output equals both | `reference matches: True` for every case | Pass |
| Extra samples | `Grace`/`Say "hi"` rows, UTF-8 name `Zoë` | Matches reference; UTF-8 preserved | Pass | Pass |
| Unit tests | 6 test methods (15+ assertions) | All pass, exit code `0` | `Ran 6 tests — OK`, exit code `0` | Pass |
| Failure check | Copy of the lab writing with `QUOTE_NONE` (no quoting) | Non-zero exit | exit code `1` | Pass |

## Raw Output

```text
Case: comma inside a quoted name
  written file:      'name,score\r\n"Ada, Jr.",7\r\n'
  reference matches: True
  read back:         [{'name': 'Ada, Jr.', 'score': 7}]
Case: empty data writes only the header
  written file:      'name,score\r\n'
  reference matches: True
  read back:         []
test_ada_jr_survives_write_and_read (test_csv_round_trip.CsvRoundTripTest.test_ada_jr_survives_write_and_read) ... ok
test_comma_name_is_one_field_and_file_is_utf8 (test_csv_round_trip.CsvRoundTripTest.test_comma_name_is_one_field_and_file_is_utf8) ... ok
test_empty_data_produces_only_the_header (test_csv_round_trip.CsvRoundTripTest.test_empty_data_produces_only_the_header) ... ok
test_reference_agrees_with_expected_table (test_csv_round_trip.CsvRoundTripTest.test_reference_agrees_with_expected_table) ... ok
test_written_file_matches_expected_table (test_csv_round_trip.CsvRoundTripTest.test_written_file_matches_expected_table) ... ok
test_written_file_matches_reference_implementation (test_csv_round_trip.CsvRoundTripTest.test_written_file_matches_reference_implementation) ... ok

----------------------------------------------------------------------
Ran 6 tests in 0.002s

OK
```
