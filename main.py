#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a single fixed analysis (baked-in constants, no network, no
clock, no randomness) to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to /output/entry.txt. Deterministic: two runs produce byte-identical
output.
"""

import os

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 Dec, up 7% after crashing "
    "to $40,953 on 6 Dec, its lowest since Jan 2024; November fell 23%. "
    "US spot ETFs bled $1.8bn in the "
    "week to 4 Dec, led by BlackRock IBIT at $1.5bn, with November "
    "outflows of $6.2bn. The selling looks exhausted: "
    "$4.3bn of leveraged positions liquidated, "
    "$7bn of losses realised on 5-6 Dec, 133,000 BTC hit "
    "exchanges on 5 Dec, most since the FTX collapse, funding went "
    "negative twice in three days, and Fear & Greed sits at 8. Leverage "
    "flushed and shorts paying longs: the marginal seller is gone, so the "
    "bounce has room. Fed decides 9 Dec; markets price ~90% odds of a "
    "hike to 4.00-4.25%. Call: $52,000 on Christmas Day, range "
    "$44,000-$58,000, confidence 55%. Wrong if ETF outflows top $1bn "
    "in a week or BTC closes below $41,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
