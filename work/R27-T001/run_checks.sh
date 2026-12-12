#!/usr/bin/env bash
set -euo pipefail

python3 27_Day_Python_with_mongodb/applied-labs/r27-t001/example.py
python3 -m unittest discover -s 27_Day_Python_with_mongodb/applied-labs/r27-t001 -p "test_*.py" -v
