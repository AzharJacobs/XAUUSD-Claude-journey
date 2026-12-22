# Forward test journal (demo)

- **What runs:** ZoneSweepEA v1.3, unchanged, one copy.
- **Started:** Mon 21 Dec 2026. Times are SAST.
- **Review:** after 40 closed trades. No rule changes before that.
- **Each day:** how gold moved, what kind of day, which setups came up, what was taken and why, and how long the EA was on.

## Score so far

| Trades | Wins | Total R |
|---|---|---|
| 4 | 2 | +2.80 |

## Trades

| # | Opened | Closed | Setup | Dir | Entry | SL | TP | Exit | R |
|---|---|---|---|---|---|---|---|---|---|
| F1 | 21 Dec 05:25 | 21 Dec 06:40 | MAIN | BUY | 3647.802 | 3642.693 | 3662.802 | 3662.802 | +2.94 |
| F2 | 21 Dec 06:05 | 21 Dec 06:48 | FVG | SELL | 3655.972 | 3669.078 | 3629.760 | 3669.078 | -1.00 |
| F3 | 21 Dec 10:50 | 21 Dec, between 12:00 and 14:52 | MAIN | BUY | about 3643.9 | 3639.195 | 3658.914 | SL | about -1.0 |
| F4 | 22 Dec 08:10 | 22 Dec 08:21 | FVG | SELL | 3606.273 | 3609.694 | 3599.905 | 3599.905 | +1.86 |

F3 is not in the EA's trade log, because it closed while the EA was off (21 Dec 12:56 to 14:52). The balance fell by $23.86, which fits a full SL. It had been over +1R in profit. To confirm from the MT5 history.

Not counted: the MAIN sell opened on 18 Dec, before the test. It hit its SL on 21 Dec at 01:09 (-1.0R).

## Days

Read from TradingView (`OANDA:XAUUSD`, 5m), so prices can differ slightly from Exness.

### Mon 21 Dec: early high, then down all day
- Up to about 3690 by 03:00, then lower for the rest of the day.
- **F1 (won):** bought the sweep of the low near 3644 at 05:20. Quick bounce to TP.
- **F2 (lost):** sold while that bounce was still running.
- **F3 (lost):** bought near 3640 at 10:50. Bounced to about 3652, over +1R, then sold off.
- **Lesson to watch:** F3 was in good profit and gave it all back.

### Tue 22 Dec (up to 10:28): still falling
- Spike to about 3628 at 05:25, then down to about 3590.
- **F4 (won):** sold the 08:00 wick near 3612, with the fall. TP in 11 minutes.

## Paper check: 50% off at +1.3R, SL to entry (MAIN only)

The EA does not do this. It is tracked here to compare after 40 trades. Why: `docs/tradingview_review.md`.

| # | EA result | With 50% off |
|---|---|---|
| F1 | +2.94 | about +2.12 |
| F3 | about -1.0 | to confirm: needs the Exness 5m candles to see if it reached +1.3R |
