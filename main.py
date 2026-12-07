#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — writes the entry to /output/entry.txt and prints it."""

import os

ENTRY = (
    "Bitcoin is $47,000 on 7 December, rebounding 7% from a $40,907 low on "
    "5 December, its lowest since January 2024. The crash was a fear trade "
    "\u2014 AI breaking encryption \u2014 not a fundamentals break: no protocol "
    "change, no exchange failure, and exchange balances remain near "
    "multi-year lows. But with the Fed meeting on 9\u201310 December and ETF "
    "flows still negative, buyers have no reason to chase. Expect choppy "
    "consolidation into year-end. Christmas Day call: $47,000, "
    "range $42,000\u2013$52,000. Confidence: 60%. Wrong if: BTC breaks "
    "$52,000 on strong ETF inflows, or loses $41,000 on a hawkish Fed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
