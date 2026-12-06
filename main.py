#!/usr/bin/env python3
"""One line to your past self moments before that trade.

Writes the entry to /output/entry.txt (gate: UTF-8, 1-280 characters,
single line, not only whitespace; no extra files, no network).
"""

import os

ENTRY = (
    "Past me, don't open that 25x long at 3:12am — the candle you're "
    "chasing already topped, and by 6am your liquidation email will "
    "arrive before your alarm does."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
