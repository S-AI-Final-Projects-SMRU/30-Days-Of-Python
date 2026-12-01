# R27-T001: In-memory document-store adapter

This applied activity practices the insert, find, and update ideas from Day 27. `InMemoryDocumentStore` implements a small document-store interface using local Python data. It is a test adapter, not a MongoDB client or a real database integration.

## Run the example

From the repository root, run:

```sh
python3 27_Day_Python_with_mongodb/applied-labs/r27-t001/example.py
```

The example inserts `{"id": 1, "name": "Ada"}`, updates the name to `Grace`, and finds ID `1`. Expected output:

```text
{'id': 1, 'name': 'Grace'}
```

Inserting another document with ID `1` raises `ValueError` so an existing document is not silently replaced.

## Run the tests

From the repository root, run:

```sh
python3 -m unittest discover -s 27_Day_Python_with_mongodb/applied-labs/r27-t001 -p "test_*.py"
```

The tests cover the insert/update/find flow, duplicate and missing IDs, missing documents, and preservation of a document's ID.
