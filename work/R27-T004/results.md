# Verification Evidence: R27-T004

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library)

## Commands

```bash
python3 13_Day_List_comprehension/applied-labs/r27-t004/example.py
python3 -m unittest discover -s 13_Day_List_comprehension/applied-labs/r27-t004 -p "test_*.py" -v
./work/R27-T004/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Mixed input | `[-2, -1, 0, 1, 2]` | `{-2: 4, 0: 0, 2: 4}`; input unchanged | `{-2: 4, 0: 0, 2: 4}`; input unchanged | Pass |
| Odd only | `[1, 3, 5]` | `{}` | `{}` | Pass |
| Invariant over sequence | start `[-2, -1, 0, 1, 2]`; append 4, remove -2, append 7, remove 0 | Keys = evens in list, values = key², list unchanged by the call, after every step | `invariant=True` for all 4 steps; start list unchanged | Pass |
| Invariant rejects bad output | missing key / odd key / wrong square | `invariant_holds` is `False` | `False` for all three | Pass |
| Unit tests | 8 test methods (20+ assertions) | All pass, exit code `0` | `Ran 8 tests — OK`, exit code `0` | Pass |
| Failure check | Copy of the lab with the `if n % 2 == 0` filter removed | Non-zero exit | exit code `1` | Pass |

## Raw Output

```text
[-2, -1, 0, 1, 2] -> {-2: 4, 0: 0, 2: 4}
  matches expected: True, input unchanged: True
[1, 3, 5] -> {}
  matches expected: True, input unchanged: True
Sequence starting from [-2, -1, 0, 1, 2]:
  append 4   state=[-2, -1, 0, 1, 2, 4] mapping={-2: 4, 0: 0, 2: 4, 4: 16} invariant=True
  remove -2  state=[-1, 0, 1, 2, 4] mapping={0: 0, 2: 4, 4: 16} invariant=True
  append 7   state=[-1, 0, 1, 2, 4, 7] mapping={0: 0, 2: 4, 4: 16} invariant=True
  remove 0   state=[-1, 1, 2, 4, 7] mapping={2: 4, 4: 16} invariant=True
test_expected_fixture (test_even_squares.TestContract.test_expected_fixture) ... ok
test_input_is_not_modified (test_even_squares.TestContract.test_input_is_not_modified) ... ok
test_mixed_input (test_even_squares.TestContract.test_mixed_input) ... ok
test_odd_only_gives_empty_dict (test_even_squares.TestContract.test_odd_only_gives_empty_dict) ... ok
test_invariant_holds_after_every_operation (test_even_squares.TestInvariant.test_invariant_holds_after_every_operation) ... ok
test_invariant_holds_on_fixture (test_even_squares.TestInvariant.test_invariant_holds_on_fixture) ... ok
test_invariant_rejects_wrong_mappings (test_even_squares.TestInvariant.test_invariant_rejects_wrong_mappings) ... ok
test_unknown_operation_is_rejected (test_even_squares.TestInvariant.test_unknown_operation_is_rejected) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
```
