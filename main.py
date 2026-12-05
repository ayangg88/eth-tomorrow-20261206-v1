"""ETH tomorrow price call: writes the forecast to /output/entry.txt.

Call built 2026-12-06 from live prices (CoinGecko $1,319.33, -13.14% in
24h; Kraken last $1,314.96, 24h low $1,240.01, high $1,427.31, open
$1,412.77): a liquidation-driven flush, not a bottom, with $1,240 the
last visible bid cluster. The program is deterministic: it writes one
fixed text, no network, no randomness. The invalidation is an hourly
close, not a wick: a brief dip under $1,240 that reclaims the level
does not kill the thesis, only a close below it does.
"""

import os

ENTRY = (
    "ETH breaks $1,240 and trades toward $1,180 tomorrow. "
    "The -13% day is momentum, not a bottom: every bounce today was sold, "
    "longs are still trapped above $1,400, and $1,240 is the last visible "
    "bid cluster \u2014 once it goes, stop-losses cascade into thin weekend "
    "liquidity and there is no size bidding below. "
    "Wrong if ETH reclaims $1,380 on an hourly close \u2014 that would mean "
    "buyers finally absorbed the selling."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
