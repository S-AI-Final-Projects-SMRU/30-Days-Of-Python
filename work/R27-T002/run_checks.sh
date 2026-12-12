#!/usr/bin/env bash
set -euo pipefail

python3 02_Day_Variables_builtin_functions/applied-labs/r27-t002/example.py
python3 -m unittest discover -s 02_Day_Variables_builtin_functions/applied-labs/r27-t002 -p "test_*.py" -v
