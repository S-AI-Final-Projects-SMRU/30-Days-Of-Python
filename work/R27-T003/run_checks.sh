#!/usr/bin/env bash
set -euo pipefail

python3 19_Day_File_handling/applied-labs/r27-t003/example.py
python3 -m unittest discover -s 19_Day_File_handling/applied-labs/r27-t003 -p "test_*.py" -v
