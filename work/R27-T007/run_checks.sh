#!/usr/bin/env bash
set -euo pipefail

python3 26_Day_Python_web/applied-labs/r27-t007/example.py
python3 -m unittest discover -s 26_Day_Python_web/applied-labs/r27-t007 -p "test_*.py" -v
