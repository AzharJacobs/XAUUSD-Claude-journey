# Step 3: rules v1 tested on month 3

Rules were locked in `docs/rules_v1.md` and pushed before the test. Test: 19 closed trades, 30 Nov to 18 Dec. Rerun with `python3 scripts/test_rules_v1.py`.

## Result: a pass, but a weak one

| Month 3 | Trades | Wins | Total R | Avg R |
|---|---|---|---|---|
| EA as it was | 19 | 6 | -3.52 | -0.19 |
| **Rules v1** | 11 | 4 | **+2.74** | +0.25 |

For comparison, months 1-2 with the same rules: 26 trades, 15 wins, +30.40R, avg +1.17. So the edge was much smaller on new trades.

## Rule by rule

| Rule | Month 3 | Verdict |
|---|---|---|
| 1. FVG after a big run | never came up | Not tested |
| 2. Over 2 hours past the zone | never came up | Not tested |
| 3. Zone over 3 days old | never came up | Not tested |
| 4. MAIN only in NY | skipped 8 trades: 2 wins, -3.01R | Helped (not a clean test, see `lessons.md`) |
| 5. TP 1.5x further | 5 of the 6 winners also reached it | Helped |

## By setup, with rules v1

| Setup | Trades | Wins | Total R |
|---|---|---|---|
| MAIN | 3 | 3 | +6.74 (#69, 73, 76) |
| FVG | 8 | 1 | -4.00 (won #72) |

## Why FVG lost

- **The market changed.** FVG bets that a move carries on. In months 1-2 gold mostly fell. In December it swung up and down, so moves turned around instead: #59, 62, 64, 71, 74, 75.
- **News hit #67.** It was stopped at 15:30:03 SAST on Friday 4 Dec, when price jumped. #38 was hit at 15:30:04 on Friday 6 Nov. Both are the first Friday of the month, the usual time for the US jobs report.

## What the test cannot tell us

- 11 trades is very few. The whole profit is 3 MAIN wins and 1 FVG win. If just one of them had lost, the total would be below zero.
- Only trades the EA really took are used. Skipping a trade could have opened the slot for another signal, and that is not counted.

## Decision for Step 4

- Keep rules v1 **unchanged**. Changing them now would spoil the test.
- Report MAIN and FVG separately.
- Two ideas to watch, **not rules yet**: no FVG in a swinging market, and no open trade at 15:30 SAST on US jobs report day.
