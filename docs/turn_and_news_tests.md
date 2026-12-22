# Two ideas from the chart review, tested (22 Dec)

Both rules were fixed before the first run. Replayed on 5m candles.

## 1. Wait for the turn: FAILED
Enter only when a 5m candle closes past the last small 5m high (buy) or low (sell), within 1 hour.

| | Now | With the rule |
|---|---|---|
| Demo | 76 trades, 43%, +15.5R | 16 trades, 19%, -8.5R |
| Jan-Sep | 278 trades, 41%, +42.9R, drop 16.0R | 52 trades, 48%, +10.8R, drop 5.0R |

- It skipped 36 of 43 losers, but also 24 of 33 winners, and turned 6 winners into losers. Only #3, #15 and #18 still won.
- Why: a fast flush leaves no small high nearby. On #29 the last small high was 4141, far above the TP of 4127. The best trades are gone before the "turn" shows.
- 30 minutes and 2 hours gave the same answer.

## 2. Pause around US jobs, inflation and Fed: SMALL, NOT PROVEN
No new trades from 2 hours before to 30 minutes after. Close open trades 5 minutes before.

| | Now | With the rule |
|---|---|---|
| Demo | +15.5R, drop 8.5R, streak 6 | +17.6R, drop 6.5R, streak 4 |
| Jan-Sep | +42.9R, drop 16.0R | +40.9R, drop 16.0R |

- Demo: only 4 trades touched (#33, #38, #44, #67).
- It mainly protects against a jump past the SL. Track on paper; do not add to the EA yet.
