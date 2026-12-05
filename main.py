#!/usr/bin/env python3
"""Entry for make.fun: "SOL Tomorrow: The Sharpest Call Wins".

Writes one short Solana price call for tomorrow to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.

The call was re-priced off the live tape checked 5 Dec 2026 ~15:00 WITA
(Finnhub + CoinGlass/Coinbase via press, verified by web search):
SOL $57.74 at 06:52 UTC, -14.7% on the day; the flush ran from the
2 Dec high $73.75 to the 4 Dec low $52.00, a 29.5% drop in 2 days.
The previous live entry's stated flush low ($56.51) is stale — SOL
has since traded to $52.00 — so its 23.6% math no longer describes
the actual flush. Re-anchored: the 38.2% Fibonacci retracement of
the full $73.75 -> $52.00 drop is $52.00 + 0.382 * ($73.75 - $52.00)
= $60.31, rounded to the single call $60.30 (+4.4% from the live
price, a reclaim of the broken $60 floor). Invalidation $52 sits at
the true flush low, below the current price and checkable on any chart.
The target barely moves ($60.40 -> $60.30); what changes is that every
number in the thesis is now true against today's tape.
"""

import os
import sys

CALL = (
    "SOL $60.30 tomorrow. After a 29% flush from $73.75 to $52.00 in 2 days "
    "on the quantum-scare sell-off that dragged BTC down 32% from $60,751, "
    "forced selling is spent and the 38.2% retracement is $60.31 \u2014 a "
    "dead-cat bounce into oversold relief. A close below $52 voids it."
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
