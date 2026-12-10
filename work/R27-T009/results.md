# Verification Evidence: R27-T009

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library)

## Commands

```bash
python3 06_Day_Tuples/applied-labs/r27-t009/example.py
python3 -m unittest discover -s 06_Day_Tuples/applied-labs/r27-t009 -p "test_*.py" -v
./work/R27-T009/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Contract | `((1, 2), (3, 4))` by `(2, -1)` | `((3, 1), (5, 3))`; input unchanged | `((3, 1), (5, 3))`; input `((1, 2), (3, 4))` | Pass |
| Extra fixture | empty, `(0, 0)` shift, negative shift | `()`, unchanged point, `((-4, 3), (7, 4))` | as expected | Pass |
| Scale: 1 point | `make_points(1)` | correct; 2 additions | correct; 2 | Pass |
| Scale: 100 points | `make_points(100)` | correct; 200 additions | correct; 200 | Pass |
| Scale: 10,000 points | `make_points(10000)` | correct; 20,000 additions | correct; 20,000 | Pass |
| Speed threshold | none (counts reported, not times) | n/a | n/a | n/a |
| Unit tests | 7 test methods (25+ assertions) | All pass, exit code `0` | `Ran 7 tests — OK`, exit code `0` | Pass |
| Failure check | Copy that applies `-dy` instead of `dy` | Non-zero exit | exit code `1` | Pass |

## Raw Output

```text
translate(((1, 2), (3, 4)), 2, -1) = ((3, 1), (5, 3))
input after call: ((1, 2), (3, 4))

 points  additions  per point  correct  unchanged
      1          2        2.0     True       True
    100        200        2.0     True       True
  10000      20000        2.0     True       True
test_contract_example (test_translate.TestContract.test_contract_example) ... ok
test_every_fixture_case (test_translate.TestContract.test_every_fixture_case) ... ok
test_input_unchanged_and_result_is_new_tuples (test_translate.TestContract.test_input_unchanged_and_result_is_new_tuples) ... ok
test_empty_input_does_no_work (test_translate.TestInputScale.test_empty_input_does_no_work) ... ok
test_example_runs_in_fresh_process (test_translate.TestInputScale.test_example_runs_in_fresh_process) ... ok
test_operation_count_grows_linearly (test_translate.TestInputScale.test_operation_count_grows_linearly) ... ok
test_three_bounded_sizes_are_correct_and_counted (test_translate.TestInputScale.test_three_bounded_sizes_are_correct_and_counted) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.021s

OK
```
