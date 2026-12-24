# Checking the MT5 audit against my notes (24 Dec)

- All 84 trades found, total +16.6R. The first 76 non-duplicate trades match my rebuild in setup, side and result. Only #38 differs: -1.24R real, -1.0R replayed (slippage on the jobs report).
- **One label in the audit is wrong.** It says "4H trend filter said up" on every FVG trade, sells too. In the EA's log a 1 means "with the trade's direction", not "up" (`trend_h4` is multiplied by the trade direction). The filter worked: all 24 FVG trades with log details were with the 4H trend.
- Both reads agree on the main problems: profit given back, trades against a move still running, right idea but stopped first.

## The 7 trades after 18 Dec 12:10 (#78-84), not used when the ideas were made

| | EA | 50% off at +1.3R (MAIN) | TP at 1.25R |
|---|---|---|---|
| #78 | -1.00 | +0.65 | +1.25 |
| #79 | +2.94 | +2.12 | +1.25 |
| #80 FVG | -1.00 | -1.00 | -1.00 |
| #81 | -1.00 | +0.65 | +1.25 |
| #82 FVG | +1.86 | +1.86 | +1.25 |
| #83 | +1.50 | +1.40 | +1.25 |
| #84 | -1.00 | -1.00 | -1.00 |
| **Total** | **+2.3R, 3 wins** | **+4.7R, 5 wins** | **+4.25R, 5 wins** |

A good sign on new trades, but only 7. Worked out from the best profit in the audit. #83 and #84 were not replayed candle by candle.
