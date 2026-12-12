#!/usr/bin/env bash
set -euo pipefail

python3 26_Day_Python_web/applied-labs/r27-t010/example.py
python3 -m unittest discover -s 26_Day_Python_web/applied-labs/r27-t010 -p "test_*.py" -v
