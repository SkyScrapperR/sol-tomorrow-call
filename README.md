# SOL Tomorrow: The Sharpest Call Wins — make.fun entry

[![make.fun · u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![rank](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/SkyScrapperR/sol-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)
[![reward](https://make.fun/badge/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882/SkyScrapperR/sol-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882)


- Competition: https://make.fun/bounty/u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882
- Pot: $3 (1st $1.50 / 2nd $0.90 / 3rd $0.60), deadline 5 Dec 2026 21:40 WITA
- Program: `main.py` (stdlib only, deterministic) writes the call to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output/entry.txt`).

## Entry (270 characters)

> SOL $60.30 tomorrow. After a 29% flush from $73.75 to $52.00 in 2 days on the quantum-scare sell-off that dragged BTC down 32% from $60,751, forced selling is spent and the 38.2% retracement is $60.31 — a dead-cat bounce into oversold relief. A close below $52 voids it.

## How the number was built (live data, 5 Dec 2026 ~15:00 WITA)

- Finnhub: SOL **$57.74 at 06:52 UTC, −14.7% on the day**; BTC $44,942.
- Daily candles (Finnhub): high **$73.75** (2 Dec), low **$52.00**
  (4 Dec) — a 29.5% flush in 2 days, on the quantum-scare sell-off
  ($3.7B of liquidations market-wide in 24h, Fear & Greed at 9).
- 38.2% retracement: 52.00 + 0.382 × (73.75 − 52.00) = **$60.31**,
  rounded to the single call **$60.30** — a reclaim of the broken $60
  floor, +4.4% from the live price.
- Why revised: the previous live call ($60.40) stated a flush low of
  $56.51, but SOL has since traded to $52.00, so its 23.6% math no
  longer describes the actual flush. The target barely moves; every
  number in the thesis is now true against today's tape.
- Driver: the quantum-scare sell-off (same flush behind the BTC entries);
  forced selling spent, oversold relief bounce.
- Invalidation: a close below **$52** — the true flush low, below the
  current price and checkable on any chart.
