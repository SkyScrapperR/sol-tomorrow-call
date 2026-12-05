#!/usr/bin/env python3
"""Entry for make.fun: "SOL Tomorrow: The Sharpest Call Wins".

Writes one short Solana price call for tomorrow to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The call was priced off live CoinGecko data checked 5 Dec 2026 ~08:20 WITA:
SOL $56.48, -17.9% in 24h; 3-day hourly high $72.83 (2 Dec 09:00 UTC) and
low $56.51 (4 Dec 23:00 UTC), a 22.4% flush. BTC was down 14.9% in 24h
at the same check, confirming a market-wide flush rather than a SOL-only
move. The 23.6% Fibonacci
retracement of that drop is $56.51 + 0.236 * ($72.83 - $56.51) = $60.36,
rounded to the single call $60.40. Invalidation $52 sits at the day's
intraday-low zone (Finnhub/CoinGlass 24h low $51.74-$53.00), below the
current price and checkable on any chart.
"""

import os
import sys

CALL = (
    "SOL $60.40 tomorrow. After a 22% flush from $72.83 to $56.51 in 3 days "
    "on the quantum-scare sell-off that dragged BTC down 15% in 24h, forced "
    "selling is spent and the 23.6% retracement is $60.36 \u2014 a dead-cat "
    "bounce into oversold relief. A close below $52 voids it."
)


def main() -> int:
    if not (1 <= len(CALL) <= 300):
        print(f"call length {len(CALL)} out of range 1-300", file=sys.stderr)
        return 1
    if CALL != CALL.strip():
        print("call has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the call, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    # Read back and verify: the file must hold exactly the call, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != CALL:
        print("entry.txt does not match the call after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
