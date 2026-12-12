#!/usr/bin/env bash
set -euo pipefail

python3 18_Day_Regular_expressions/applied-labs/r27-t008/example.py
python3 -m unittest discover -s 18_Day_Regular_expressions/applied-labs/r27-t008 -p "test_*.py" -v
