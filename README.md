# SOL Tomorrow: The Sharpest Call Wins — make.fun entry

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/SkyScrapperR/sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/SkyScrapperR/sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)


- Competition: https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882
- Pot: $3 (1st $1.50 / 2nd $0.90 / 3rd $0.60), deadline 5 Dec 2026 21:40 WITA
- Program: `main.py` (stdlib only, deterministic) writes the call to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

## Entry (264 characters)

> SOL $60.40 tomorrow. After a 22% flush from $72.83 to $56.51 in 3 days on the quantum-scare sell-off that dragged BTC down 15% in 24h, forced selling is spent and the 23.6% retracement is $60.36 — a dead-cat bounce into oversold relief. A close below $52 voids it.

## How the number was built (live data, 5 Dec 2026 ~08:20 WITA)

- CoinGecko: SOL **$56.48, −17.9% in 24h**; BTC $44,780, −14.9% in 24h.
- 3-day hourly (CoinGecko market_chart): high **$72.83** (2 Dec 09:00 UTC),
  low **$56.51** (4 Dec 23:00 UTC) — a 22.4% flush.
- 23.6% retracement: 56.51 + 0.236 × (72.83 − 56.51) = **$60.36**,
  rounded to the single call **$60.40**.
- Driver: the quantum-scare sell-off (same flush behind the BTC entries);
  forced selling spent, oversold relief bounce.
- Invalidation: a close below **$52** — the day's intraday-low zone
  (Finnhub/CoinGlass 24h low $51.74–$53.00), below the current price and
  checkable on any chart.
