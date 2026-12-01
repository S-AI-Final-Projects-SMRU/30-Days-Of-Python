# R27-T001 check evidence

## Fixture

Input: insert `{"id": 1, "name": "Ada"}`, update ID `1` with `{"name": "Grace"}`, then find ID `1`.

Expected: `{'id': 1, 'name': 'Grace'}`. A second insert with ID `1` raises `ValueError` and leaves the original document unchanged.

## Results

- Example command: `python3 27_Day_Python_with_mongodb/applied-labs/r27-t001/example.py`
- Expected output: `{'id': 1, 'name': 'Grace'}`
- Actual output: `{'id': 1, 'name': 'Grace'}`
- Test command: `python3 -m unittest discover -s 27_Day_Python_with_mongodb/applied-labs/r27-t001 -p "test_*.py"`
- Actual test result: 5 tests passed (`Ran 5 tests in 0.000s`, `OK`)
- Tool versions: Python 3.14.7; Git 2.54.0 (Apple Git-157)
