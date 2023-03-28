"""Simple CLI service to inspect or append mock AuroraSignal entries."""

from __future__ import annotations

import argparse
import json
import logging
from pathlib import Path
from typing import List

from .core import build_batch, create_signal

LOG_DIR = Path("logs")
LOG_FILE = LOG_DIR / "aurora_signals.jsonl"

LOG_DIR.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("aurora")
logger.setLevel(logging.INFO)

handler = logging.FileHandler(LOG_DIR / "aurora.log", encoding="utf-8")
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler.setFormatter(formatter)
logger.addHandler(handler)


def ensure_dirs() -> None:
    """Make sure logging data folder exists before writing."""

    LOG_DIR.mkdir(parents=True, exist_ok=True)


def append_signals(signals: List) -> None:
    """Dump new signals into the rotating log file."""

    ensure_dirs()
    with LOG_FILE.open("a", encoding="utf-8") as fp:
        for signal in signals:
            json.dump(signal.serialize(), fp)
            fp.write("\n")
    logger.info("Appended %d signal(s) to %s", len(signals), LOG_FILE)


def preview_signals(limit: int = 5) -> List[str]:
    """Read the latest signals to print them in the CLI."""

    ensure_dirs()
    if not LOG_FILE.exists():
        return []

    with LOG_FILE.open("r", encoding="utf-8") as fp:
        lines = fp.readlines()

    return lines[-limit:]


def run_preview(args: argparse.Namespace) -> None:
    """Handle the preview command from argparse."""

    entries = preview_signals(limit=args.count)
    if not entries:
        print("No signals logged yet.")
        return

    for entry in entries:
        try:
            payload = json.loads(entry)
            formatted = f"{payload['timestamp']} [{payload['tag']}] {payload['commentary']}"
            print(formatted)
        except json.JSONDecodeError:
            print("corrupt line:", entry)


def run_update(args: argparse.Namespace) -> None:
    """Handle the update command from argparse."""

    bucket = build_batch(count=args.count)
    append_signals(bucket)
    print(f"Added {len(bucket)} mock signal(s).")


def main() -> None:
    """Entrypoint used by console_scripts."""

    parser = argparse.ArgumentParser(prog="aurora")
    subparsers = parser.add_subparsers(dest="command", required=True)

    preview_parser = subparsers.add_parser("preview")
    preview_parser.add_argument("--count", "-n", type=int, default=5, help="number of lines to preview")

    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("--count", "-n", type=int, default=3, help="how many signals to add")

    args = parser.parse_args()
    if args.command == "preview":
        run_preview(args)
    elif args.command == "update":
        run_update(args)


if __name__ == "__main__":
    main()
