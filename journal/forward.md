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
| F3 | 21 Dec 10:50 | 21 Dec 14:02 | MAIN | BUY | 3643.967 | 3639.195 | 3658.914 | 3639.195 | -1.00 |
| F4 | 22 Dec 08:10 | 22 Dec 08:21 | FVG | SELL | 3606.273 | 3609.694 | 3599.905 | 3599.905 | +1.86 |

F3 is not in the EA's trade log, because it closed while the EA was off (21 Dec 12:56 to 14:52). The balance fell by $23.86, which fits a full SL. It had been over +1R in profit. Confirmed from the MT5 export.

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
| F3 | -1.00 | +0.65 (reached +1.65R first) |

## Update 24 Dec, from the MT5 audit

| # | Opened | Closed | Setup | Side | R | With 50% off | TP at 1.25R |
|---|---|---|---|---|---|---|---|
| F5 | 22 Dec 17:55 | 23 Dec 17:18 | MAIN | SELL | +1.50 | +1.40 | +1.25 |
| F6 | 24 Dec 05:10 | 24 Dec 05:58 | MAIN | SELL | -1.00 | -1.00 | -1.00 |

**Forward test so far: 6 of 40 trades, 3 wins, +3.3R.** #78 to #84 side by side: `docs/audit_check.md`.

## Update 29 Dec, from the MT5 summary report

The report gives times and dollars only. Entry, SL and TP marked ~ are read from TradingView and still need the History report. R is estimated.

| # | Opened | Closed | Setup (my read) | Side | Entry | SL | TP | USD | R | With 50% off | TP at 1.25R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| F7 | ~10:30 | 10:40-11:00 | MAIN | SELL | ~3616 | ~3623 | ~3601 | -19.87 | ~-1.0 | ~-1.0 | ~-1.0 |
| F8 | ~13:05 | 16:20-16:40 | MAIN | BUY | ~3596 | ~3583 | ~3616 | -13.95 | ~-1.0 | ~-1.0 | ~-1.0 |
| F9 | ~15:40 | 17:20-17:40 | FVG | SELL | ~3592 | ~3606 | ~3565 | +27.23 | ~+2.0 | ~+2.0 | ~+1.25 |

**Forward test so far: 9 of 40 trades, 4 wins, about +3.3R.** No trades on 28 Dec. Day: 0R, but -$6.59.

- **F7:** right idea, too early. Stopped by the last push to 3624, then gold fell $75.
- **F8:** bought the drop under the 04:00 low (3595). The bounce was weak, best only about +0.2R. Sellers were in control.
- **F9:** sold the failed bounce to 3599, with the fall. Opened while F8 was still open, so a "never trade against its own trade" rule would have blocked the only winner.
- **0R but down in dollars:** F9 risked about $13.60, not $25. At that SL size 0.02 lots is over $25, so the EA rounds down to 0.01. F7 risked about $20.

### Wed 30 Dec (up to 16:42): three moves, checked against the EA's rules
Read from TradingView, not from the account. Prices are approximate.
- **Up 3531 to 3573 (03:00 to 08:25):** swept the 29 Dec 21:00 low (3537.4) and closed back. Skipped as a weak zone: price had only bounced about $11 from it. A buy near 3539 would have reached +$15.
- **Down 3573 to 3522 (08:25 to 15:25):** closed back under the 03:00 high (3556.7) near 10:45. Skipped as a weak zone: price had only dropped about $10 from it. A sell near 3556, SL 3574, would have reached 1.5R near 14:25.
- **Up 3522 to 3551 (15:25 to 16:15):** swept the 03:00 low (3530.8). Skipped as a major swing. The first close back was near 14:40, so SL 3526 would have been hit before the real turn.
- **FVG, borderline:** 29 Dec 17:00 gap (3567 to 3574.7). The candle body looks just under the size rule. If Exness counted it, a sell near 3566 around 07:40 reached +2R near 12:25.
- **Keep the filters:** on Jan-Sep the skipped signals lost 22.9R and 7.5R (`docs/older_candles_results.md`).

**Azhar's chart read, 30 Dec (marked afterwards, so hindsight):**
- **Buy 3537 to 3566:** the 29 Dec 21:30 low, swept to about 3530.7 at 03:05 and retested at 03:25 (low about 3534.7, closed back above). Entry after that candle near 3539, SL near 3529.7, target 3566 hit about 07:35: about +2.8R. An SL at 3530.7 sits on the exact low.
- **Sell 3571 to 3530.7:** old support near 3568 (held 22 and 23 Dec, broke 29 Dec) retested from below at 08:20. High 3573. SL above the zone near 3579.6, target reached about 14:25: about +4.7R.
- **The EA has no version of the sell.** A swing low is only ever a buy zone for it.

### Wed 30 Dec, evening
- Up to 3559 at 17:05, then down to 3513.7 by about 19:50. Fed minutes at 21:00: spike to 3537.2 (21:15), back to 3517.8 (22:10), about 3522 at 22:57.
- First plan under rules v2 written at 22:57: G1, buy only on a 5M close above 3537.2.

### Thu 31 Dec, 08:30 check-in (reading only, no trades today)
- **Night:** low 3509.2 at 03:00, just under the 30 Dec low (3513.7), closed back above at 03:05, then straight up to 3579.6 (about 06:05). The strongest part was 04:40 to 05:00.
- **G1 (withdrawn):** would not have triggered. 3513.7 broke at 03:00 before price reached 3537.2.
- **ZoneSweep:** a MAIN buy near 3516 was possible (SL about 3508, target about 3531 by 03:50). It may have been skipped as a major swing. Needs the report to confirm.
- **Now (08:30):** 3567. Dip to 3557 at 07:30, bounce to 3571 at 08:00. Buyers won the night, but the bigger move since 24 Dec is still down.
- **Levels:** 3580 (night high), 3557 (07:30 low), 3509 (night low). US jobless claims at 15:30.
- **10:30:** 3567, unchanged. Highs are getting lower (3580, 3573.6 at 09:00) but 3557 held; dip to 3559 at 09:45 was bought. Resting. No trades today.
- **14:30:** 3556. Failed again at 3574 (11:25), broke 3557 at about 12:15, low 3548.4 (12:55). Bounce stopped at 3563 (13:35). Sellers are taking back control: 3580, 3574, 3563. For the record only, not a trade: a break sell near 3554, SL 3575, 2R at about 3512. 1H trend rule not checked. US claims at 15:30.
- **16:50:** 3578. My 14:30 read (sellers in control) was wrong. Second low held at 3550.6 (15:20), claims were in line (188K), price broke 3563 at about 15:40 and ran to 3591.4 (16:20). Now pulling back. The break sell noted at 14:30 (3554, SL 3575) would have lost 1R. Not counted: rest day.
- **18:15, day close:** 3571. Second push reached 3594.1 (17:05) and failed, back to 3565.2 (18:00). Day: 3509 low, 3594 high.
- **Levels for Mon 4 Jan:** G2 buy on a sweep of 3548.4 (grade A), G3 sell on a failed retest under 3594 (grade C). No plan for 3509 or 3594 as sweeps: both look like major swings, which setup 1 skips. 3599 and 3624 will be older than 5 days by Monday.
- **To check:** ZoneSweep trades on 30 and 31 Dec, from the MT5 History report.
