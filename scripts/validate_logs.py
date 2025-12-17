#!/usr/bin/env python3
"""Validates that log messages follow the expected application order."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

from searchmarket.services.log_sequence_validator import LogSequenceValidator  # noqa: E402
from searchmarket.services.logging_setup import LOG_FILE  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate SearchMarket log ordering")
    parser.add_argument("logfile", nargs="?", help="Path to the log file", default=str(LOG_FILE))
    args = parser.parse_args()
    log_path = Path(args.logfile)
    if not log_path.exists():
        raise SystemExit(f"Log file {log_path} does not exist")
    lines = log_path.read_text(encoding="utf-8").splitlines()
    validator = LogSequenceValidator(expected_order=("user-service", "publisher", "subscriber"))
    if validator.validate(lines):
        print("Log order is correct")
    else:
        raise SystemExit("Log order violation detected")


if __name__ == "__main__":
    main()
