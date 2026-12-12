#!/usr/bin/env bash
set -euo pipefail

python3 22_Day_Web_scraping/applied-labs/r27-t006/example.py
python3 -m unittest discover -s 22_Day_Web_scraping/applied-labs/r27-t006 -p "test_*.py" -v
