#!/usr/bin/env bash
set -euo pipefail

python3 06_Day_Tuples/applied-labs/r27-t009/example.py
python3 -m unittest discover -s 06_Day_Tuples/applied-labs/r27-t009 -p "test_*.py" -v
