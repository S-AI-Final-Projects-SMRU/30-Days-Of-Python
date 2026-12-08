# Verification Evidence: R27-T007

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library)
* Flask (adapter tests only): `Flask 3.1.3`, installed in a temporary virtual environment outside the repo. The pure handler needs no third-party package.

## Commands

```bash
python3 26_Day_Python_web/applied-labs/r27-t007/example.py
python3 -m unittest discover -s 26_Day_Python_web/applied-labs/r27-t007 -p "test_*.py" -v
./work/R27-T007/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input body | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Valid | `{"a": 2, "b": 3}` | `200`, `{"sum": 5}` | `(200, {'sum': 5})` | Pass |
| Missing b | `{"a": 2}` | `400` | `(400, {'error': 'missing field: b'})` | Pass |
| String input | `{"a": "2", "b": 3}` | `400` (rejected) | `(400, {'error': 'a must be a number'})` | Pass |
| Other rejects | `"b": "3"`, `true`, `not json`, `[2, 3]` | `400` | `400` with a matching error | Pass |
| Worked trace | `{"a": 2, "b": 3}` | input → parsed → validated → sum → output | same five stages | Pass |
| README example executable | worked-example block in README | printed output equals the README's text block | equal | Pass |
| Flask adapter | `POST /add` with the same bodies | same `(status, payload)` as `handle_add` | same (with Flask installed) | Pass |
| Unit tests, no Flask | 8 test methods | pure tests pass; adapter tests skipped | `Ran 8 tests — OK (skipped=2)`, exit `0` | Pass |
| Unit tests, with Flask | 8 test methods | all pass | `Ran 8 tests — OK`, exit `0` | Pass |
| Failure check | Copy where the sum is `a - b` | Non-zero exit | exit code `1` | Pass |

## Raw Output (system Python, Flask not installed)

```text
{"a": 2, "b": 3}       -> (200, {'sum': 5})
{"a": 2}               -> (400, {'error': 'missing field: b'})
{"a": "2", "b": 3}     -> (400, {'error': 'a must be a number'})

Worked trace for {"a": 2, "b": 3}:
  input: '{"a": 2, "b": 3}'
  parsed: {'a': 2, 'b': 3}
  validated: (2, 3)
  sum: 5
  output: (200, {'sum': 5})
test_contract_over_http (test_flask_app.TestFlaskAdapter.test_contract_over_http) ... skipped 'Flask is not installed (pip install flask)'
test_route_matches_pure_handler (test_flask_app.TestFlaskAdapter.test_route_matches_pure_handler) ... skipped 'Flask is not installed (pip install flask)'
test_example_runs_in_fresh_process (test_handler.TestPublishedExampleIsExecutable.test_example_runs_in_fresh_process) ... ok
test_readme_worked_example_output_matches (test_handler.TestPublishedExampleIsExecutable.test_readme_worked_example_output_matches) ... ok
test_contract (test_handler.TestPureHandler.test_contract) ... ok
test_every_fixture_case (test_handler.TestPureHandler.test_every_fixture_case) ... ok
test_rejected_trace_stops_before_sum (test_handler.TestWorkedTrace.test_rejected_trace_stops_before_sum) ... ok
test_success_trace_goes_through_every_stage (test_handler.TestWorkedTrace.test_success_trace_goes_through_every_stage) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.017s

OK (skipped=2)
```

## Raw Output (temporary venv with Flask 3.1.3)

```text
test_contract_over_http (test_flask_app.TestFlaskAdapter.test_contract_over_http) ... ok
test_route_matches_pure_handler (test_flask_app.TestFlaskAdapter.test_route_matches_pure_handler) ... ok
test_example_runs_in_fresh_process (test_handler.TestPublishedExampleIsExecutable.test_example_runs_in_fresh_process) ... ok
test_readme_worked_example_output_matches (test_handler.TestPublishedExampleIsExecutable.test_readme_worked_example_output_matches) ... ok
test_contract (test_handler.TestPureHandler.test_contract) ... ok
test_every_fixture_case (test_handler.TestPureHandler.test_every_fixture_case) ... ok
test_rejected_trace_stops_before_sum (test_handler.TestWorkedTrace.test_rejected_trace_stops_before_sum) ... ok
test_success_trace_goes_through_every_stage (test_handler.TestWorkedTrace.test_success_trace_goes_through_every_stage) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.064s

OK
```
