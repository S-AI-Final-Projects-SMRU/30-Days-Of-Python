# R27-T001: Document-Store Interface & In-Memory Test Adapter

Added applied lab for Day 27 (`27_Day_Python_with_mongodb`).

## Purpose

Defines a minimal `DocumentStore` interface (`insert`, `find`, `update`) and an `InMemoryDocumentStore` test adapter using only the Python standard library.

### Distinction from a Real MongoDB Integration

* **In-memory test adapter (`InMemoryDocumentStore`)**: Stores deep copies of dictionaries in a local Python `dict` keyed by an explicit `"id"` field, requires no network or database server, and sets `is_real_mongodb = False`.
* **Real MongoDB integration (`pymongo`)**: Connects to a live MongoDB server/cluster via `pymongo.MongoClient(MONGODB_URI)`, generates BSON `ObjectId` values for `_id`, and executes updates with operators such as `$set`.

## Contract & Expected Behavior

* **Inputs**:
  1. `insert({"id": 1, "name": "Ada"})`
  2. `update(1, {"name": "Grace"})`
  3. `find(1)`
  4. `insert({"id": 1, "name": "Duplicate"})`
* **Expected Result**:
  * `find(1)` returns `{"id": 1, "name": "Grace"}` (`name == "Grace"`).
  * Duplicate `id` insertion raises `DuplicateDocumentError` (`ValueError` subclass).

## Running the Example & Tests

```bash
python3 27_Day_Python_with_mongodb/applied-labs/r27-t001/example.py
python3 -m unittest discover -s 27_Day_Python_with_mongodb/applied-labs/r27-t001 -p "test_*.py"
```
