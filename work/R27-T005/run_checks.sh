#!/usr/bin/env bash
set -euo pipefail

python3 08_Day_Dictionaries/applied-labs/r27-t005/example.py
python3 -m unittest discover -s 08_Day_Dictionaries/applied-labs/r27-t005 -p "test_*.py" -v
