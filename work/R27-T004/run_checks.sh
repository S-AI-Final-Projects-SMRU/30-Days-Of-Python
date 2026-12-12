#!/usr/bin/env bash
set -euo pipefail

python3 13_Day_List_comprehension/applied-labs/r27-t004/example.py
python3 -m unittest discover -s 13_Day_List_comprehension/applied-labs/r27-t004 -p "test_*.py" -v
