"""Christmas Day Bitcoin Call: best-reasoned BTC forecast.

Writes one short English analysis of Bitcoin ending with a single
price call for Christmas Day 2026 to entry.txt. Stdlib only, no network.
"""

import os

ENTRY = (
    "Bitcoin crashed into Christmas week. From a $59,600 close on "
    "1 December it fell to $40,900 on 5 December, its lowest since "
    "January 2024, then bounced to $47,201 on 6 December. The trigger "
    "was fear, not supply: a US cryptography warning revived quantum risk, "
    "spot ETFs bled $715.6m on 3 December and $535.7m on 4 December "
    "($1.8bn that week, IBIT $1.54bn), and $2.2bn of longs were liquidated "
    "on 4 December. Yet funding never flipped negative and open interest "
    "fell 18%, so the flush is largely done. Supply stays capped at 450 "
    "BTC a day since the April 2024 halving. Next: the Fed meeting on "
    "9 December, CPI on 10 December, and ETF flows turning. Christmas Day "
    "call: $52,000, range $44,000-$58,000, 55% confidence. Wrong if ETFs "
    "bleed another $1bn in a week or $40,900 breaks."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if os.path.isdir(out_dir):
        path = os.path.join(out_dir, "entry.txt")
    else:
        path = out_dir
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
