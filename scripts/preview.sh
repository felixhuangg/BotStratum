#!/usr/bin/env sh
# Quick helper to read the most recent signals.

python -m src.cli preview -n "${1:-5}"
