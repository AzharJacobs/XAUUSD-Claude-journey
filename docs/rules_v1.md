# Rules v1 (locked before the month 3 test)

Everything in ZoneSweepEA v1.3 stays the same, plus these 5 rules. Built from months 1-2 only.

| # | Setup | Rule |
|---|---|---|
| 1 | FVG | Skip if price moved more than 1.5 average 1H candles (last 24) in the trade's direction over the last 4 hours |
| 2 | MAIN | Skip if the close back comes more than 24 candles of 5M (2 hours) after the zone was first touched |
| 3 | MAIN | Skip if the zone's swing candle is more than 72 hours old |
| 4 | MAIN | Only in NY: from 14:00 SAST (15:00 from 1 Nov) to the NY close (23:00, or 00:00 from 1 Nov) |
| 5 | Both | TP 1.5x further from entry than the EA's TP. SL unchanged |

## The test

- **Trades:** every closed trade from 28 Nov to 18 Dec. One run, no changes afterwards.
- **How:** each trade is replayed on 5M candles. One open trade per setup. If SL and TP fall in the same candle, it counts as a loss.
- **A trade still open when the data ends** is valued at the last price.
- **Pass:** the rules make more total R than the EA did, **and** the total is above zero.
- Each rule is also checked on its own. A skip rule helped if the trades it skipped lost money overall.
