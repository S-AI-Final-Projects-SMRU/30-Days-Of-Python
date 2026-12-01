# Verification Evidence: R27-T001

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test Runner: `python3 -m unittest` (standard library)

## Commands Executed

1. Fresh-process example run:
   ```bash
   python3 27_Day_Python_with_mongodb/applied-labs/r27-t001/example.py
   ```
2. Automated test discovery:
   ```bash
   python3 -m unittest discover -s 27_Day_Python_with_mongodb/applied-labs/r27-t001 -p "test_*.py" -v
   ```
3. Check script (exits non-zero on failure):
   ```bash
   ./work/R27-T001/run_checks.sh
   ```

## Inputs, Expected vs. Actual Results

| Step / Test Case | Input | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| Insert document | `store.insert({"id": 1, "name": "Ada"})` | Returns `{'id': 1, 'name': 'Ada'}` | `Inserted: {'id': 1, 'name': 'Ada'}` | Pass |
| Update document | `store.update(1, {"name": "Grace"})` | Returns `{'id': 1, 'name': 'Grace'}` | `Updated: {'id': 1, 'name': 'Grace'}` | Pass |
| Find document | `store.find(1)` | Returns `{'id': 1, 'name': 'Grace'}` (`name == 'Grace'`) | `Find(1): {'id': 1, 'name': 'Grace'}` | Pass |
| Reject duplicate ID | `store.insert({"id": 1, "name": "Duplicate"})` | Raises `DuplicateDocumentError`; existing doc remains unchanged | `Duplicate ID rejected: True` | Pass |
| Unit tests (`unittest`) | 4 test methods (10+ assertions) | All tests pass, exit code `0` | `Ran 4 tests in 0.000s — OK` (exit code `0`) | Pass |

## Raw `unittest` Output

```text
test_distinguished_from_real_mongodb_and_isolates_mutations (test_document_store.TestInMemoryDocumentStore.test_distinguished_from_real_mongodb_and_isolates_mutations) ... ok
test_duplicate_id_is_rejected (test_document_store.TestInMemoryDocumentStore.test_duplicate_id_is_rejected) ... ok
test_insert_update_and_find_contract (test_document_store.TestInMemoryDocumentStore.test_insert_update_and_find_contract) ... ok
test_missing_document_and_example_runner (test_document_store.TestInMemoryDocumentStore.test_missing_document_and_example_runner) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```
