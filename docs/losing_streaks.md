# Losing streaks

All EA signals (MAIN + FVG), replayed on 5m candles. Script: `scripts/streaks.py`.

| | Trades | Win | Longest streak | Streaks of 5+ | Worst drop |
|---|---|---|---|---|---|
| Demo | 76 | 43% | 6 | 2 | 8.5R |
| Jan-Sep | 278 | 41% | 12 | 8 | 16.0R |

## Why they happen
- With about 4 wins in 10, long streaks come by chance. Shuffling the same trades gives a typical longest streak of 6 (demo) and 9 (Jan-Sep); 1 time in 20 it is 10 and 14.
- Most streaks mix buys and sells, so it is usually not one wrong direction. Clear exceptions: 16-19 Oct (4 buys into a fall) and 4 Dec (3 buys into a slide).
- After 2 losses in a row the next trade was poor on the demo (1 of 8 won) but normal on Jan-Sep (46% of 35). Not a signal.

## What was tested

| Change | Demo | Jan-Sep | Verdict |
|---|---|---|---|
| As it is | +15.5R, drop 8.5, longest 6 | +42.9R, drop 16.0, longest 12 | base |
| 50% off at +1.3R, SL to entry (MAIN) | +15.9R, drop 9.3, longest 6 | +43.6R, drop 12.1, longest 8 | Best on Jan-Sep, no help on demo |
| Half risk after 3 losses, until a win | +12.9R, drop 7.3 | +43.6R, drop 14.7 | Small help |
| Half risk after 2 losses, until a win | +15.6R, drop 6.3 | +39.7R, drop 15.1 | Small help |
| Stop for the day after 2 losses | +14.7R, drop 9.0 | +33.3R, drop 18.5 | Worse |
| Pause 24h after 2 losses in a row | +19.4R, drop 6.0 | +18.4R, drop 18.2 | Failed on Jan-Sep |
| No same direction within 24h of a loss | +13.0R, drop 6.5 | +15.8R, drop 20.6 | Failed on Jan-Sep |

No tested rule removes the streaks. The dependable control is risk per trade.

## Risk per trade and the $200 safety stop

| Risk | $200 stop is reached at | Drop of 8.5R (demo) | Drop of 16R (Jan-Sep) |
|---|---|---|---|
| $25 | 8R | about $213 | $400 |
| $10 | 20R | $85 | $160 |

At $25 a normal bad run is enough to pause the EA. An older MT5 test over several years had a drop of 39R, so $10 is not a guarantee either.

## Update 22 Dec: closer TP (`scripts/closer_tp.py`)

| TP | Demo | Jan-Sep |
|---|---|---|
| EA now | 43%, +15.5R, drop 8.5, longest 6 | 41%, +42.9R, drop 16.0, longest 12 |
| 1.5R | 43%, +6.5R, drop 8.5, longest 6 | 47%, +46.2R, drop 10.5, longest 8 |
| **1.25R** | 51%, +11.8R, drop 7.5, longest 4 | 50%, +37.5R, drop 9.0, longest 7 |
| 1.0R | 57%, +10.0R, drop 8.0, longest 4 | 52%, +14.0R, drop 9.0, longest 6 |
| 0.75R | 63%, +8.0R, drop 6.7, longest 4 | 61%, +17.7R, drop 8.3, longest 6 |
| 0.5R | 70%, +3.5R, drop 5.0, longest 3 | 69%, +10.0R, drop 11.5, longest 5 |

First change that shortened the streak in both periods. It costs profit, and the levels around it are uneven, so 1.25R may be partly luck. Track on paper next to the EA; no change to v1.3.

Chance of at least one run of 6 losses in 100 trades: 85% at a 41% win rate, 55% at 50%, 21% at 60%, 5% at 70%.
