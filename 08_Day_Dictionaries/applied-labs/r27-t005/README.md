# R27-T005: Inventory mapping (deterministic fixture lab)

Added applied lab for Day 8 (`08_Day_Dictionaries`). It is not one of the original numbered exercises.

## What it does

`apply_changes(stock, changes)` adds signed changes to a stock dictionary and returns a **new** dict (it uses `stock.copy()`, as shown in the lesson). If any item would go below zero it raises `NegativeStockError` and the original is left unchanged.

| Stock | Changes | Result |
| :--- | :--- | :--- |
| `{"tea": 3}` | `{"tea": -2, "coffee": 4}` | `{"tea": 1, "coffee": 4}` |
| `{"tea": 3}` | `{"tea": -4}` | raises `NegativeStockError`; stock stays `{"tea": 3}` |

## Injected time, storage and events (contribution focus)

`InventoryService` does not create its own dependencies. It is given:

- **storage**: `JsonFileStorage`, a JSON file in a folder you pass in
- **clock**: `FixedClock`, which returns a fixed, repeatable timestamp instead of the real time
- **events**: a plain list, where every applied or rejected change is recorded

`run_scenario(folder)` runs the local `FIXTURE` with fresh copies of all three. Two runs in two separate temporary folders, or in two separate Python processes, give exactly the same stock, events and file text. No network is used.

## Run

```bash
python3 08_Day_Dictionaries/applied-labs/r27-t005/example.py
python3 -m unittest discover -s 08_Day_Dictionaries/applied-labs/r27-t005 -p "test_*.py"
```
