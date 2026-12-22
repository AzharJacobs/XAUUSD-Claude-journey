# Plan v2 tested on older candles (Jan to Sep 2026)

The rules and the script were pushed before the test was run. Spread used: $0.28, as in that data.

## 1. Quiet day NY sweep: FAILED. Dropped.

| | Trades | Wins | Total R | Avg R |
|---|---|---|---|---|
| Data the idea came from (Sep-Dec) | 18 | 83% | +22.6 | +1.26 |
| **Older candles (Jan-Sep)** | 63 | 30% | **-13.1** | -0.21 |
| Needed to pass | 20+ | 50%+ | | +0.20 |

- It lost with cut-offs of 50%, 60%, 70% and 80%, so it was not just a bad number.
- **Why it lost:** quiet days often woke up in NY and the push carried on. On 25 of the 44 losers, price went at least 2x the SL distance against the trade the same day. About half the losers were over within 30 minutes.
- The good result in Sep-Dec was mostly luck: only 11 days.

## 2. The opposite idea (v1.4 filters): also FAILED on the demo trades

v1.4 was planned before the demo: skip trades while today's range is under 3.6x the average 1H candle, and skip FVG in London hours. The plan was to check it on the demo trades.

| Demo trades | Trades | Wins | Total R |
|---|---|---|---|
| All (v1.3) | 76 | 33 | +15.3 |
| Kept by v1.4 | 27 | 9 | -2.1 |
| Skipped by v1.4 | 49 | 24 | **+17.4** |

So "quiet day" is not a reliable clue in either direction. Do not build v1.4.

## 3. The EA as it is

Rebuilt from candles, one trade per setup, without the weekly and safety pauses. Jan-Sep matches the earlier MT5 test closely (MAIN 196 trades here, 201 in MT5).

| | Jan-Sep | Sep-Dec |
|---|---|---|
| MAIN | 196 trades, 43% wins, +33.7R | 70 trades, 40% wins, +6.8R |
| FVG | 81 trades, 37% wins, +9.0R | 36 trades, 36% wins, +3.0R |

- **Jan-Sep is not new proof.** The EA was built and checked with that data. Sep-Dec is the fair part: small and positive.
- The Sep-Dec rebuild includes the signals the real EA missed, so it differs from the real +14.3R.

## Corrections to what I wrote before

- **Keep the "major swing" and "weak zone" filters on.** In Jan-Sep the skipped signals lost: -22.9R and -7.5R. I had said the major swing filter may be hurting. That was wrong.
- **Keep the normal TP.** 1.5x further made +15.2R in Jan-Sep against +33.7R with the normal TP.
- **"Skip zones over 3 days old" does not hold:** those made +2.0R in Jan-Sep.

## Decision

- Keep ZoneSweepEA v1.3 **unchanged**. Four extra skip rules, the further TP and v1.4 all failed or changed sign on other data.
- One thing to watch, not a rule: MAIN in Asia made about nothing in both periods (+0.6R from 64, -2.0R from 27). NY made most of the profit.
- Next: the forward test on demo with the EA as it is, and find out why 27 signals were missed.
