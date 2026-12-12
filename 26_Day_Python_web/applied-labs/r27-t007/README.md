# R27-T007: Pure API handler (executable lesson example)

Added applied lab for Day 26 (`26_Day_Python_web`). It is not one of the original numbered exercises.

## What it does

`handle_add(body)` takes a JSON request body as text and returns `(status, payload)`. It is a plain function, so it can be tested without starting a server.

| Request body | Status | Payload |
| :--- | :--- | :--- |
| `{"a": 2, "b": 3}` | `200` | `{"sum": 5}` |
| `{"a": 2}` (missing b) | `400` | `{"error": "missing field: b"}` |
| `{"a": "2", "b": 3}` (string) | `400` | `{"error": "a must be a number"}` |

Invalid JSON, a body that is not an object, and `true`/`false` values are also rejected with `400`.

## Worked explanation: input → intermediate state → output

`add_with_trace(body)` records each step:

1. **input**: the raw text body, exactly as a web framework would receive it
2. **parsed**: `json.loads` turns the text into a Python dict
3. **validated**: both `a` and `b` are present and are real numbers (not strings, not bools)
4. **sum**: `a + b`
5. **output**: `(status, payload)`, which the web layer turns into an HTTP response

The example below is run by `test_handler.py`, and its printed output must match the block after it exactly.

<!-- worked-example -->
```python
from example import add_with_trace

status, payload, trace = add_with_trace('{"a": 2, "b": 3}')
for stage, value in trace:
    print(f"{stage}: {value!r}")
print(status, payload)
```

```text
input: '{"a": 2, "b": 3}'
parsed: {'a': 2, 'b': 3}
validated: (2, 3)
sum: 5
output: (200, {'sum': 5})
200 {'sum': 5}
```

## Flask adapter (after the pure tests pass)

`flask_app.py` adds a `POST /add` route that only passes the raw body to `handle_add()` and returns `jsonify(payload), status`. `test_flask_app.py` checks that the route returns exactly what the pure handler returns. Those tests are skipped if Flask isn't installed (`pip install flask`), so the pure tests still run anywhere.

## Run

```bash
python3 26_Day_Python_web/applied-labs/r27-t007/example.py
python3 -m unittest discover -s 26_Day_Python_web/applied-labs/r27-t007 -p "test_*.py"
```
