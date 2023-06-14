#!/usr/bin/env sh
# Append a few fresh mock signals so the log file keeps growing.

python -m src.cli update -n "${1:-3}"
