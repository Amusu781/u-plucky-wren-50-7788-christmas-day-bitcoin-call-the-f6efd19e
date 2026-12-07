#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry for make.fun bounty
u-plucky-wren-50-7788-christmas-day-bitcoin-call-the-f6efd19e.

Writes one quantified BTC price call for Christmas Day 2026 to
/output/entry.txt. No network access; all figures are baked in from
the Binance BTCUSDT daily tape as of 7 Dec 2026 (05:20 WAT).

Levels (flush $59,639.82 -> $40,832.87 = $18,806.95):
  38.2% retrace $48,017.12, 50% $50,236.35, 61.8% $52,455.57.
Headline $50,240 is the 50% retrace rounded off the round number.
"""

import os

ENTRY = (
    "Bitcoin flushed from $59,639.82 (2 Dec high) to $40,832.87 (4 Dec low): "
    "$18,806.95, down 31.5% in two days. It has since reclaimed $47,241, a "
    "$6,408 (+15.7%) bounce off the low, already recovering 34.1% of the "
    "flush, holding above the 5 Dec low of $42,939. The 3 Dec candle flushed "
    "to $42,000; the 5 Dec close was $46,428.74. The retrace ladder is exact: "
    "38.2% is $48,017, 50% is $50,236, 61.8% is $52,456, and the 2 Dec close "
    "of $52,853 caps the move. A daily close above $47,509 (6 Dec high) "
    "confirms momentum toward the midpoint; with 18 days to Christmas and "
    "recent daily ranges near $5,000, a grind to the 50% retrace is the base "
    "case, not a return to $59,640. Call: BTC $50,240 on Christmas Day 2026, "
    "range $46,500-$53,500, confidence 55%. Wrong if a daily close falls "
    "below $43,000."
)


def main():
    os.makedirs("/output", exist_ok=True)
    # Harness limit: 1-800 characters. Fail loudly rather than emit a
    # gate-failing entry.
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} chars"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
