# Lessons: "When I see X -> do Y"

> **Update:** none of these lessons became a rule. After testing on other data, the EA stays as it is. See `docs/older_candles_results.md`.

> Update: two of these lessons (2 and 5) did not hold up when checked on signals the EA never traded. See `docs/day_findings.md`.

- Built from **months 1-2 only** (28 Sep to 27 Nov): 57 trades, 27 wins, +18.81R. The copy trade #35 is left out.
- The 19 trades from 30 Nov on were **not used**. They are the test in Step 3.
- "#" is the trade number in `journal/trades.md`. Charts are in `journal/charts/`, a note per trade is in `journal/notes.md`.
- These lessons were found and measured on the same trades, so expect them to look worse on new ones.

## Lessons to test

### 1. FVG after a big run -> skip it
**See:** price already moved more than 1.5 average 1H candles in the trade's direction over the last 4 hours.
**Do:** no FVG trade. The bounce usually has further to go and hits the SL.

| | Trades | Wins | Total R | Proof |
|---|---|---|---|---|
| After a big run | 6 | 1 | -3.00 | lost #8, 13, 40, 45, 46; won #54 |
| Calmer | 10 | 7 | +10.94 | won #10, 20, 30, 33, 47, 50, 58; lost #6, 16, 23 |

### 2. Price sits past the zone for over 2 hours -> skip it
> Update 22 Dec: did not hold on Jan-Sep. Slow ones did as well as fast ones there. See `docs/tradingview_review.md`.
**See (MAIN):** price touched the zone, then stayed around or past it for more than 2 hours before closing back.
**Do:** no trade. A real sweep snaps back fast. A slow one means price has accepted the new level.

| | Trades | Wins | Total R | Proof |
|---|---|---|---|---|
| Over 2 hours | 4 | 0 | -4.24 | lost #26, 31, 36, 38 |
| Faster | 37 | 19 | +15.11 | clean ones: #3, 18, 29, 48, 52 |

### 3. Zone older than 3 days -> skip it
**See (MAIN):** the swing that made the zone is more than 72 hours old.
**Do:** no trade.

| | Trades | Wins | Total R | Proof |
|---|---|---|---|---|
| Older than 3 days | 6 | 1 | -3.51 | lost #25, 26, 37, 39, 41; won #42 |
| Fresher | 35 | 18 | +14.38 | |

### 4. MAIN signal outside NY -> skip it
**See (MAIN):** the signal comes in Asia or London.
**Do:** only take MAIN in the NY session (from 14:00 SAST, or 15:00 from 1 Nov).

| MAIN | Trades | Wins | Total R |
|---|---|---|---|
| NY | 20 | 12 | +12.60 |
| Asia | 16 | 6 | +0.67 |
| London | 5 | 1 | -2.40 |

- FVG does **not** need this rule: outside NY it won 5 of 9 (+5.92R).
- **Not a clean test:** the Step 1 summary already showed NY was best over all three months.

### 5. The trade is winning -> aim further
**See:** price often keeps going after the TP.
**Do:** test a TP 1.5x further away, with the same SL.

| Replayed on 5M candles | Wins | Total R | Month 1 | Month 2 |
|---|---|---|---|---|
| TP as it is now | 27 | +19.05 | +12.78 | +6.27 |
| TP 1.5x further | 24 | +32.39 | +19.93 | +12.46 |

- 24 of the 27 winners also reached the further TP. The 3 that did not: #19, 20, 33.
- Gold fell a long way in this period, which helps far targets. This may not last.

## Things that did not help (leave them alone)

| Change | Total R (now +19.05) |
|---|---|
| SL 1.25x wider | +14.33 |
| SL 1.5x wider | +13.53 |
| SL 2x wider | +11.65 |
| Move SL to break-even at +1R | +14.98 |

- 13 of the 30 losers did reach the TP within 24 hours of the stop (such as #23, 45, 51). It is tempting to widen the SL, but it costs more than it saves.

## Seen, but not enough proof for a rule

- **MAIN buys were weaker than sells:** buys 9 of 24 (+1.33R), sells 10 of 17 (+9.54R). Gold was falling, so this may just be the market.
- **Open trade during big US news:** #38 (6 Nov 15:30 SAST, a very fast drop) slipped past its SL to -1.24R. One trade only.
- **1H trend:** no clear help in Step 1, so there is no rule.
