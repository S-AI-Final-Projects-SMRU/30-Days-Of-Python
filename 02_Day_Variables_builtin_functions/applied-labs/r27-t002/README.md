# R27-T002: Typed Profile Normalizer (boundary-focused lab)

Added applied lab for Day 2 (`02_Day_Variables_builtin_functions`). It is not one of the original numbered exercises.

## The boundary condition

Day 2 shows casting with `int()`, `str()` and `bool()`. The catch is that `bool()` of **any non-empty string is `True`**:

```python
bool("false")  # True
bool("")       # False
```

So a normalizer that does `bool(record["active"])` turns `"false"` into `True`. This lab parses the text instead: only `"true"` or `"false"` are accepted (ignoring case and surrounding spaces), and anything else is rejected.

## Contract

| Input | Result |
| :--- | :--- |
| `{"name": " Ada ", "age": "20", "active": "false"}` | `{"name": "Ada", "age": 20, "active": False}` |
| `age="twenty"` | `ValueError` (rejected) |

Invalid or empty input is rejected too:
- `name` that is blank or only spaces → `ValueError`
- `age` that is empty, negative, a decimal like `"20.5"`, or a bool → error
- `active` that isn't true/false, such as `"yes"` or `""` → `ValueError`
- a missing field → `ValueError`

## Run

```bash
python3 02_Day_Variables_builtin_functions/applied-labs/r27-t002/example.py
python3 -m unittest discover -s 02_Day_Variables_builtin_functions/applied-labs/r27-t002 -p "test_*.py"
```
