# R27-T010: Pure API handler (regression-focused lab)

Added applied lab for Day 26 (`26_Day_Python_web`). It is not one of the original numbered exercises.

## What it does

`handle_add(body)` takes a JSON request body as text and returns `(status, payload)`. It is a plain function, so it is tested without starting a server.

| Request body | Status | Payload |
| :--- | :--- | :--- |
| `{"a": 2, "b": 3}` | `200` | `{"sum": 5}` |
| `{"a": 2}` (missing b) | `400` | `{"error": "missing field: b"}` |
| `{"a": "2", "b": 3}` (string) | `400` | `{"error": "a must be a number"}` |

## Regression guard: a one-line mutant (contribution focus)

The **decisive condition** is the line that rejects non-numbers:

```py
if not is_number(data[name]):  # DECISIVE CONDITION
```

`test_mutant.py` creates a **temporary mutant**. It copies `example.py` in memory with only that line changed to:

```py
if data[name] is None:  # mutant: accepts strings and booleans
```

A **focused test** then sends `{"a": "2", "b": 3}` and `{"a": true, "b": 3}`, and expects `400` for both.

| Code | Focused test |
| :--- | :--- |
| real `example.py` | **passes** (both rejected with 400) |
| one-line mutant | **fails** (`"2" + 3` crashes, and `true + 3` returns 200 with sum 4) |

So if someone ever weakens that condition, the test suite catches it. The mutant is never saved in the repo.

## Flask adapter (after the pure tests pass)

`flask_app.py` adds a `POST /add` route that only calls `handle_add()` and returns `jsonify(payload), status`. Its tests are skipped when Flask isn't installed.

## Run

```bash
python3 26_Day_Python_web/applied-labs/r27-t010/example.py
python3 -m unittest discover -s 26_Day_Python_web/applied-labs/r27-t010 -p "test_*.py"
```
