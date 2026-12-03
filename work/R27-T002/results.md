# Verification Evidence: R27-T002

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library)

## Commands

```bash
python3 02_Day_Variables_builtin_functions/applied-labs/r27-t002/example.py
python3 -m unittest discover -s 02_Day_Variables_builtin_functions/applied-labs/r27-t002 -p "test_*.py" -v
./work/R27-T002/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Contract fixture | `{"name": " Ada ", "age": "20", "active": "false"}` | `{"name": "Ada", "age": 20, "active": False}` | `{'name': 'Ada', 'age': 20, 'active': False}` | Pass |
| Reject word age | `age="twenty"` | `ValueError` | `ValueError: age must be a whole number, got 'twenty'` | Pass |
| Boundary | `bool("false")` vs normalizer | `bool` gives `True`, normalizer gives `False` | `True` / `False` | Pass |
| Invalid/empty input | `active` in `"yes"`, `"0"`, `""`, `"   "`; `age` in `""`, `"-1"`, `"20.5"`, `True`; blank `name`; missing field | Rejected | Rejected | Pass |
| Unit tests | 10 test methods (20+ assertions) | All pass, exit code `0` | `Ran 10 tests — OK`, exit code `0` | Pass |
| Failure check | Copy of the lab with `normalize_active` broken | Non-zero exit | exit code `1` | Pass |

## Raw Output

```text
Input:           {'name': ' Ada ', 'age': '20', 'active': 'false'}
bool('false') =  True <- the boundary this lab avoids
Normalized:      {'name': 'Ada', 'age': 20, 'active': False}
age='twenty':    rejected -> age must be a whole number, got 'twenty'
test_case_and_spaces_are_ignored (test_normalize_profile.TestActiveBoundary.test_case_and_spaces_are_ignored) ... ok
test_other_text_and_empty_are_rejected (test_normalize_profile.TestActiveBoundary.test_other_text_and_empty_are_rejected) ... ok
test_real_bools_pass_through (test_normalize_profile.TestActiveBoundary.test_real_bools_pass_through) ... ok
test_string_false_is_not_true (test_normalize_profile.TestActiveBoundary.test_string_false_is_not_true) ... ok
test_age_edges (test_normalize_profile.TestAgeAndNameBoundaries.test_age_edges) ... ok
test_blank_name_and_missing_field_are_rejected (test_normalize_profile.TestAgeAndNameBoundaries.test_blank_name_and_missing_field_are_rejected) ... ok
test_invalid_ages_are_rejected (test_normalize_profile.TestAgeAndNameBoundaries.test_invalid_ages_are_rejected) ... ok
test_age_twenty_is_rejected (test_normalize_profile.TestContract.test_age_twenty_is_rejected) ... ok
test_fixture_yields_expected_record (test_normalize_profile.TestContract.test_fixture_yields_expected_record) ... ok
test_input_record_is_not_modified (test_normalize_profile.TestContract.test_input_record_is_not_modified) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.000s

OK
```
