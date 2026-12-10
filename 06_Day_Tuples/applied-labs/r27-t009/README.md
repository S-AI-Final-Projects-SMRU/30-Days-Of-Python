# R27-T009: Coordinate tuples (input-scale experiment)

Added applied lab for Day 6 (`06_Day_Tuples`). It is not one of the original numbered exercises.

## What it does

`translate(points, dx, dy)` shifts every 2D point and returns **new** tuples. Tuples can't be changed in place, so the input stays the same.

| Input | Shift `(dx, dy)` | Result |
| :--- | :--- | :--- |
| `((1, 2), (3, 4))` | `(2, -1)` | `((3, 1), (5, 3))` |
| `()` (no points) | any | `()` |

## Input-scale experiment (contribution focus)

`scale_experiment()` runs three **bounded** input sizes: 1, 100 and 10,000 points. For each one it:

- checks that **every** point moved correctly, and that the input is unchanged
- reports the **number of additions** done (counted by `AddCounter`)

| Points | Additions | Per point |
| ---: | ---: | ---: |
| 1 | 2 | 2.0 |
| 100 | 200 | 2.0 |
| 10,000 | 20,000 | 2.0 |

The work grows linearly: exactly 2 additions per point (`x + dx`, `y + dy`). The lab deliberately reports **counts, not times**. A speed threshold such as "must finish in 5 ms" would pass or fail depending on the machine, but the counts are the same everywhere.

## Run

```bash
python3 06_Day_Tuples/applied-labs/r27-t009/example.py
python3 -m unittest discover -s 06_Day_Tuples/applied-labs/r27-t009 -p "test_*.py"
```
