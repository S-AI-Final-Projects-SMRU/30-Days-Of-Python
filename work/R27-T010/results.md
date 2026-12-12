# Verification Evidence: R27-T010

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library)
* Flask (adapter test only): `Flask 3.1.3`, installed in a temporary virtual environment outside the repo. The pure handler needs no third-party package.

## Commands

```bash
python3 26_Day_Python_web/applied-labs/r27-t010/example.py
python3 -m unittest discover -s 26_Day_Python_web/applied-labs/r27-t010 -p "test_*.py" -v
./work/R27-T010/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input body | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Valid | `{"a": 2, "b": 3}` | `200`, `{"sum": 5}` | `(200, {'sum': 5})` | Pass |
| Missing b | `{"a": 2}` | `400` | `(400, {'error': 'missing field: b'})` | Pass |
| String input | `{"a": "2", "b": 3}` | `400` (rejected) | `(400, {'error': 'a must be a number'})` | Pass |
| Other fixture | missing a, `"b": "3"`, `true`, `null`, invalid JSON, array, floats | 400 / 400 / 400 / 400 / 400 / 400 / 200 `0.5` | as expected | Pass |
| Focused test on real code | strings and bools | both `400` | both `400` → passes | Pass |
| Focused test on one-line mutant | `if data[name] is None:` replaces the decisive line (in memory only) | focused test fails | `"2" + 3` → `TypeError`; `true + 3` → `200 {'sum': 4}` → fails | Pass |
| Flask adapter | `POST /add` with 4 bodies | same as `handle_add` | same (with Flask installed) | Pass |
| Unit tests, no Flask | 8 test methods | pass; 1 adapter test skipped | `Ran 8 tests — OK (skipped=1)`, exit `0` | Pass |
| Unit tests, with Flask | 8 test methods | all pass | `Ran 8 tests — OK`, exit `0` | Pass |
| Failure check | Copy of the lab with the mutant written into `example.py` | Non-zero exit | exit code `1` | Pass |

## Raw Output (system Python, Flask not installed)

```text
{"a": 2, "b": 3}       -> (200, {'sum': 5})
{"a": 2}               -> (400, {'error': 'missing field: b'})
{"a": "2", "b": 3}     -> (400, {'error': 'a must be a number'})
test_route_matches_pure_handler (test_flask_app.TestFlaskAdapter.test_route_matches_pure_handler) ... skipped 'Flask is not installed (pip install flask)'
test_contract (test_handler.TestContract.test_contract) ... ok
test_every_fixture_case (test_handler.TestContract.test_every_fixture_case) ... ok
test_example_runs_in_fresh_process (test_handler.TestContract.test_example_runs_in_fresh_process) ... ok
test_is_number (test_handler.TestContract.test_is_number) ... ok
test_decisive_condition_is_present_once (test_mutant.TestDecisiveConditionMutant.test_decisive_condition_is_present_once) ... ok
test_focused_test_fails_on_mutant (test_mutant.TestDecisiveConditionMutant.test_focused_test_fails_on_mutant) ... ok
test_focused_test_passes_on_correct_code (test_mutant.TestDecisiveConditionMutant.test_focused_test_passes_on_correct_code) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.018s

OK (skipped=1)
```

## Raw Output (temporary venv with Flask 3.1.3)

```text
test_route_matches_pure_handler (test_flask_app.TestFlaskAdapter.test_route_matches_pure_handler) ... ok
test_contract (test_handler.TestContract.test_contract) ... ok
test_every_fixture_case (test_handler.TestContract.test_every_fixture_case) ... ok
test_example_runs_in_fresh_process (test_handler.TestContract.test_example_runs_in_fresh_process) ... ok
test_is_number (test_handler.TestContract.test_is_number) ... ok
test_decisive_condition_is_present_once (test_mutant.TestDecisiveConditionMutant.test_decisive_condition_is_present_once) ... ok
test_focused_test_fails_on_mutant (test_mutant.TestDecisiveConditionMutant.test_focused_test_fails_on_mutant) ... ok
test_focused_test_passes_on_correct_code (test_mutant.TestDecisiveConditionMutant.test_focused_test_passes_on_correct_code) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.175s

OK
```
