# Verification Evidence: R27-T008

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library); `re` and `datetime` from the standard library

## Commands

```bash
python3 18_Day_Regular_expressions/applied-labs/r27-t008/example.py
python3 -m unittest discover -s 18_Day_Regular_expressions/applied-labs/r27-t008 -p "test_*.py" -v
./work/R27-T008/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Leap day | `2024-02-29` | accepted, `ok` | `{'status': 'ok', 'date': '2024-02-29'}` | Pass |
| Not a leap year | `2023-02-29` | pattern matches; rejected | groups `{year: 2023, month: 02, day: 29}`; status `invalid` | Pass |
| No token | `No date in this line` | no result | `{'status': 'empty', 'date': None}` | Pass |
| Extra fixture | `2024-13-01`, `2024-04-31`, `1900-02-29` / `2000-02-29`, `12024-02-29` | invalid, invalid, invalid / ok, empty | as expected | Pass |
| Recovery | invalid → empty → `2024-02-29`, same scanner | statuses `invalid, empty, ok`; `last_valid` = `2024-02-29` | as expected, no restart | Pass |
| Unit tests | 7 test methods (25+ assertions) | All pass, exit code `0` | `Ran 7 tests — OK`, exit code `0` | Pass |
| Failure check | Copy that skips `datetime.date` validation | Non-zero exit | exit code `1` | Pass |

## Raw Output

```text
'Invoice dated 2023-02-29 is overdue'    -> {'status': 'invalid', 'date': None, 'token': '2023-02-29', 'error': 'day 29 must be in range 1..28 for month 2 in year 2023'}
'No date in this line'                   -> {'status': 'empty', 'date': None}
'Leap day 2024-02-29 works'              -> {'status': 'ok', 'date': '2024-02-29'}
last valid date after recovery: 2024-02-29
test_2023_02_29_matches_pattern_but_is_rejected (test_extract_date.TestContract.test_2023_02_29_matches_pattern_but_is_rejected) ... ok
test_every_fixture_case (test_extract_date.TestContract.test_every_fixture_case) ... ok
test_leap_day_2024_accepted (test_extract_date.TestContract.test_leap_day_2024_accepted) ... ok
test_text_without_token_gives_no_result (test_extract_date.TestContract.test_text_without_token_gives_no_result) ... ok
test_error_then_empty_then_recovery_in_same_scanner (test_extract_date.TestRecovery.test_error_then_empty_then_recovery_in_same_scanner) ... ok
test_example_runs_in_fresh_process (test_extract_date.TestRecovery.test_example_runs_in_fresh_process) ... ok
test_last_valid_survives_later_errors (test_extract_date.TestRecovery.test_last_valid_survives_later_errors) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.017s

OK
```
