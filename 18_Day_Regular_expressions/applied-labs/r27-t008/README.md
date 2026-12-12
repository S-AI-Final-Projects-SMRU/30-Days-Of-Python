# R27-T008: Date token with named groups (error / empty / recovery lab)

Added applied lab for Day 18 (`18_Day_Regular_expressions`). It is not one of the original numbered exercises.

## What it does

The regex only finds text that **looks** like a date, using named groups:

```py
r"\b(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})\b"
```

A separate step, `datetime.date(year, month, day)`, checks whether it is a **real** calendar date.

| Input text | Pattern matches? | Result |
| :--- | :--- | :--- |
| `"Leap day 2024-02-29 works"` | yes | `{"status": "ok", "date": "2024-02-29"}` |
| `"Invoice dated 2023-02-29 is overdue"` | yes | `{"status": "invalid", ...}` (2023 is not a leap year) |
| `"No date in this line"` | no | `{"status": "empty", "date": None}` (no result) |

A regex can't know about leap years or month lengths, which is why validation is kept separate.

## Error, empty, then recovery (contribution focus)

`DateScanner` processes inputs one after another in the same object. The demo feeds it:

1. `2023-02-29`, which gives the **invalid** (error) state
2. a line with no token, which gives the **empty** state
3. `2024-02-29`, a **successful recovery** on the next valid input

The program is not restarted between steps. The scanner's `history` keeps all three results, and `last_valid` becomes `2024-02-29`.

## Run

```bash
python3 18_Day_Regular_expressions/applied-labs/r27-t008/example.py
python3 -m unittest discover -s 18_Day_Regular_expressions/applied-labs/r27-t008 -p "test_*.py"
```
