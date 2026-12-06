# Verification Evidence: R27-T005

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library)

## Commands

```bash
python3 08_Day_Dictionaries/applied-labs/r27-t005/example.py
python3 -m unittest discover -s 08_Day_Dictionaries/applied-labs/r27-t005 -p "test_*.py" -v
./work/R27-T005/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Signed changes | `{"tea": 3}` + `{"tea": -2, "coffee": 4}` | `{"tea": 1, "coffee": 4}`; original unchanged | `{'tea': 1, 'coffee': 4}`; original `{'tea': 3}` | Pass |
| Negative rejected | `{"tea": 3}` + `{"tea": -4}` | `NegativeStockError`; original unchanged | raised (`tea` would be -1); original `{'tea': 3}` | Pass |
| Edge cases | new item `{"milk": -1}`; `{"tea": -3}` | raises; `{"tea": 0}` allowed | raises; `{'tea': 0}` | Pass |
| Injected storage/clock/events | fixture via `InventoryService` | saved file updated only on success; events `applied` then `rejected` with fixed times | as expected (`00:00:00`, `00:00:01`) | Pass |
| Two isolated runs | `run_scenario` in two temp folders, and `example.py` in two fresh processes | identical results / identical stdout | `two isolated runs agree: True`; stdout equal | Pass |
| Unit tests | 8 test methods (20+ assertions) | All pass, exit code `0` | `Ran 8 tests — OK`, exit code `0` | Pass |
| Failure check | Copy of the lab that only rejects stock below -100 | Non-zero exit | exit code `1` | Pass |

## Raw Output

```text
apply_changes({'tea': 3}, {'tea': -2, 'coffee': 4}) = {'tea': 1, 'coffee': 4}
apply_changes({'tea': 3}, {'tea': -4}) raised: stock would go negative: {'tea': -1}
original after both calls: {'tea': 3}
scenario result: {"events": [{"changes": {"coffee": 4, "tea": -2}, "time": "2026-01-01T00:00:00", "type": "applied"}, {"changes": {"tea": -4}, "time": "2026-01-01T00:00:01", "type": "rejected"}], "file_text": "{\"coffee\": 4, \"tea\": 1}", "final_stock": {"coffee": 4, "tea": 1}}
two isolated runs agree: True
test_contract_result (test_inventory.TestApplyChanges.test_contract_result) ... ok
test_negative_change_raises_and_original_unchanged (test_inventory.TestApplyChanges.test_negative_change_raises_and_original_unchanged) ... ok
test_new_item_cannot_start_negative_and_zero_is_allowed (test_inventory.TestApplyChanges.test_new_item_cannot_start_negative_and_zero_is_allowed) ... ok
test_success_does_not_modify_original (test_inventory.TestApplyChanges.test_success_does_not_modify_original) ... ok
test_applied_change_is_saved_and_recorded (test_inventory.TestInjectedDependencies.test_applied_change_is_saved_and_recorded) ... ok
test_rejected_change_leaves_storage_unchanged (test_inventory.TestInjectedDependencies.test_rejected_change_leaves_storage_unchanged) ... ok
test_two_fresh_processes_agree (test_inventory.TestIsolatedRunsAgree.test_two_fresh_processes_agree) ... ok
test_two_isolated_folders_agree (test_inventory.TestIsolatedRunsAgree.test_two_isolated_folders_agree) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.048s

OK
```
