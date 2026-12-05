# R27-T004: Filtered comprehension (state/invariant lab)

Added applied lab for Day 13 (`13_Day_List_comprehension`). It is not one of the original numbered exercises.

## What it does

`even_squares(numbers)` uses a dict comprehension with a filter to map each even integer to its square:

```py
{n: n * n for n in numbers if n % 2 == 0}
```

| Input | Expected output |
| :--- | :--- |
| `[-2, -1, 0, 1, 2]` | `{-2: 4, 0: 0, 2: 4}` |
| `[1, 3, 5]` (odd only) | `{}` |

The comprehension builds a new dict, so the input list is never changed.

## Invariant (contribution focus)

For any list `numbers` and `mapping = even_squares(numbers)`:

1. The keys of `mapping` are exactly the even values in `numbers`.
2. Every value is the square of its key.
3. `numbers` is the same before and after the call.

`run_operations()` applies a short sequence of `append` / `remove` steps to a copy of the list, rebuilds the mapping after each step, and checks the invariant every time. The starting list is left unchanged.

## Run

```bash
python3 13_Day_List_comprehension/applied-labs/r27-t004/example.py
python3 -m unittest discover -s 13_Day_List_comprehension/applied-labs/r27-t004 -p "test_*.py"
```
