#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes a single-line Bitcoin price call to /output/entry.txt.
Deterministic, standard library only. No network access.
"""

import os

ENTRY = (
    "Bitcoin bounces to $48,000 in 48 hours: the $42,000 low held twice, "
    "forced selling is spent, and a 15% one-day drop rarely extends "
    "without a snap-back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
