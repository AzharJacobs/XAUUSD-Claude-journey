# TradingView trade review

Gold on TradingView (`OANDA:XAUUSD`), times in SAST. No login, nothing traded.

- **5m chart:** 23 Nov to 22 Dec (trades #55-77, F1-F4). A few parts were not viewed: around 26 Nov, the evening of 2 Dec and part of 9-10 Dec.
- **1H chart only:** 28 Sep to 23 Nov (#1-54). TradingView's free 5m history does not go back that far, so the 5m detail for these comes from the MT5 candles (`journal/notes.md`).
- #35 is left out (copy of another trade). Results are replayed on 5m candles, so totals differ slightly from the MT5 report.

## What gold did, and how the EA handled it

| Period | On the chart | EA (replayed) | Buys | Sells |
|---|---|---|---|---|
| 28 Sep-9 Oct | Fell to about 4120, then a wide range with fast spikes both ways | 20 trades, 10 wins, +8.4R | +6.5R | +1.9R |
| 12-21 Oct | Range, one sharp drop on 14 Oct, drifting lower from 19 Oct | 9 trades, 4 wins, +1.9R | -3.3R | +5.2R |
| 22-23 Oct | Steady fall, about 4140 to 3990 | 1 trade, 1 win, +2.0R | - | +2.0R |
| 26-29 Oct | Up, then a range around 4000-4080 | 5 trades, 2 wins, +0.5R | -0.5R | +1.0R |
| 30 Oct-4 Nov | Dive to about 3870, range, then a big jump | 1 trade, 0 wins, -1.0R | -1.0R | - |
| 5-8 Nov | High near 4145, then pulled back | 1 trade, 0 wins, -1.0R | -1.0R | - |
| 9-20 Nov | Long slide, about 4140 to 3510 | 16 trades, 7 wins, +4.0R | 0.0R | +4.0R |
| 23 Nov-8 Dec | Climb to about 3800 with sharp pullbacks | 15 trades, 5 wins, -1.6R | -3.2R | +1.5R |
| 9-18 Dec | Spike to about 3850, then swings and lower | 8 trades, 4 wins, +2.5R | +2.0R | +0.5R |

These groups are small. They describe what happened; they are not rules.

## How it entered (5m chart)

| Trade | What the chart showed | Result |
|---|---|---|
| #55, #56 | Flat range low, swept twice. The second sweep went deeper and snapped straight back | lost, won |
| #57 | Fast spike to about 3575, rejected | won |
| #58 | Sold a pause after a fall | won |
| #59 | Double top near 3705, bought on the way down | lost |
| #60, #61 | Sold into a steady stair-step climb | lost, lost |
| #62, #63 | Quiet Asia range | lost, won |
| #64, #65, #66 | Bought a one-way slide with no bounce | lost x3 |
| #67 | Sold before the jump of about $66 at 15:30 | lost |
| #68, #69 | Choppy range; #69 sold the wick to about 3801 | lost, won |
| #70 | Bought a swept low | won |
| #71, #72, #73 | #71 sold too early; the two evening sells worked | lost, won, won |
| #74, #75 | Sold late, after the day's fall had finished | lost, lost |
| #76 | Double-bottom sweep, then a rally | won |
| #77 | Bought the 11:00 drop, no bounce | lost |

## Patterns seen by eye, then counted

| Looked like | Counted on MAIN signals | Verdict |
|---|---|---|
| Fast snap back wins, slow one loses | Jan-Sep: 1-3 candles 45% and +20.1R, but over 12 candles 48% and +12.4R | **Did not hold** |
| Long rejection wick is better | Jan-Sep: longest wicks 36% and +2.2R, the weakest group | **Did not hold** |
| Losers go wrong straight away | 22 of 43 losers never got to +0.5R | True, but the entry looks the same as a winner's |

## Can we cut the losses or win more? (MAIN)

| Change | Demo (52 trades) | Jan-Sep (about 197) | Verdict |
|---|---|---|---|
| EA as it is | 46% win, +12.6R, drop 6.5R | 43% win, +33.9R, drop 9.8R | base |
| **50% off at +1.3R, SL to entry** | 54% win, +13.0R, drop 7.8R | 51% win, +33.6R, drop 8.5R | **Same money, more wins. Track on paper** |
| 50% off at +1.2R, SL to entry | 56% win, +12.1R, drop 6.3R | 52% win, +29.8R, drop 7.0R | A little less money, smoother |
| 50% off at +1R, SL to entry | - | +21.3R | Too early |
| Close when 2 candles close back past the zone | 29% win, +6.8R | 32% win, +19.6R | Worse |
| Close if not in profit after 30 min | 40% win, +16.5R | 35% win, +23.3R | Failed on Jan-Sep |
| Wait for the next candle to break the signal candle | 36 trades, 56% win, +16.8R | 127 trades, 44% win, +20.3R | Failed on Jan-Sep |
| Trailing SL, bigger targets | mixed | mixed | No reliable gain |

- FVG trades: managing them gave no clear gain. Leave as is.
- On the demo, 50% off saved #4, #24, #60 and #68 (-1.0R became +0.65R). #4 and #24 only just reached +1.3R, so that part is luck-sensitive.
- It cost #32 and #42 (cut to +0.65R) and shaved the other winners.
- About 25 versions were tried in total, and Jan-Sep is data the EA was built on. Treat this as an idea, not proof.
- **Lot size:** half can only be closed from 0.02 lots up. At $25 risk that was 38 of 52 MAIN trades. At $10 risk almost none, unless on a cent account.

## Decision

- EA v1.3 stays unchanged for the 40-trade forward test.
- Each new MAIN trade also gets a paper result for "50% off at +1.3R, SL to entry" in `journal/forward.md`.
- It is only considered for the EA if, after 40 trades, it is at least level on R with a smaller drop.

## Every trade

"Best" is the furthest it went in profit before closing. "50% off" applies to MAIN only.

| # | Opened | Setup | Dir | R | Best (R) | R with 50% off |
|---|---|---|---|---|---|---|
| 1 | 29 Sep 16:35 | MAIN | SELL | +1.81 | 2.4 | +1.55 |
| 2 | 30 Sep 17:05 | MAIN | BUY | -1.00 | 0.1 | -1.00 |
| 3 | 01 Oct 03:00 | MAIN | BUY | +2.08 | 2.1 | +1.69 |
| 4 | 01 Oct 03:30 | MAIN | SELL | -1.00 | 1.3 | +0.65 |
| 5 | 02 Oct 03:30 | MAIN | BUY | +1.49 | 1.6 | +1.40 |
| 6 | 02 Oct 04:15 | FVG | SELL | -1.00 | 0.0 | -1.00 |
| 7 | 02 Oct 06:35 | MAIN | SELL | -1.00 | 0.8 | -1.00 |
| 8 | 02 Oct 19:10 | FVG | SELL | -1.00 | 0.4 | -1.00 |
| 9 | 05 Oct 06:45 | MAIN | BUY | +1.50 | 2.0 | +1.40 |
| 10 | 05 Oct 17:05 | FVG | SELL | +2.00 | 2.1 | +2.00 |
| 11 | 07 Oct 04:30 | MAIN | BUY | -1.00 | 0.2 | -1.00 |
| 12 | 07 Oct 12:40 | MAIN | BUY | -1.00 | 1.0 | -1.00 |
| 13 | 07 Oct 16:05 | FVG | SELL | -1.00 | 0.1 | -1.00 |
| 14 | 08 Oct 03:10 | MAIN | SELL | -1.00 | 0.7 | -1.00 |
| 15 | 08 Oct 04:50 | MAIN | SELL | +2.12 | 2.9 | +1.71 |
| 16 | 08 Oct 09:20 | FVG | SELL | -1.00 | 1.4 | -1.00 |
| 17 | 08 Oct 16:40 | MAIN | SELL | +1.50 | 1.5 | +1.40 |
| 18 | 08 Oct 18:10 | MAIN | BUY | +2.40 | 3.6 | +1.85 |
| 19 | 08 Oct 19:25 | MAIN | SELL | +1.47 | 1.5 | +1.39 |
| 20 | 09 Oct 14:55 | FVG | BUY | +2.02 | 2.2 | +2.02 |
| 21 | 12 Oct 07:35 | MAIN | BUY | -1.00 | 0.9 | -1.00 |
| 22 | 15 Oct 05:10 | MAIN | SELL | +1.97 | 2.2 | +1.64 |
| 23 | 16 Oct 15:00 | FVG | BUY | -1.00 | 0.5 | -1.00 |
| 24 | 16 Oct 15:40 | MAIN | BUY | -1.00 | 1.3 | +0.65 |
| 25 | 19 Oct 15:50 | MAIN | BUY | -1.00 | 0.4 | -1.00 |
| 26 | 19 Oct 18:15 | MAIN | BUY | -1.00 | 0.1 | -1.00 |
| 27 | 20 Oct 16:40 | MAIN | SELL | +1.68 | 1.8 | +1.49 |
| 28 | 21 Oct 14:30 | MAIN | SELL | +1.50 | 1.6 | +1.40 |
| 29 | 21 Oct 21:05 | MAIN | BUY | +1.73 | 2.0 | +1.52 |
| 30 | 22 Oct 08:10 | FVG | SELL | +2.00 | 2.2 | +2.00 |
| 31 | 26 Oct 09:20 | MAIN | SELL | -1.00 | 0.0 | -1.00 |
| 32 | 26 Oct 16:15 | MAIN | BUY | +1.50 | 1.5 | +0.65 |
| 33 | 28 Oct 10:25 | FVG | SELL | +1.97 | 2.3 | +1.97 |
| 34 | 28 Oct 17:15 | MAIN | BUY | -1.00 | 0.3 | -1.00 |
| 36 | 29 Oct 09:10 | MAIN | BUY | -1.00 | 0.1 | -1.00 |
| 37 | 30 Oct 10:05 | MAIN | BUY | -1.00 | 0.7 | -1.00 |
| 38 | 06 Nov 10:00 | MAIN | BUY | -1.00 | 1.3 | -1.00 |
| 39 | 09 Nov 03:10 | MAIN | SELL | -1.00 | 0.5 | -1.00 |
| 40 | 09 Nov 05:25 | FVG | BUY | -1.00 | 0.8 | -1.00 |
| 41 | 09 Nov 21:45 | MAIN | SELL | -1.00 | 0.2 | -1.00 |
| 42 | 09 Nov 22:45 | MAIN | SELL | +1.49 | 1.9 | +0.65 |
| 43 | 10 Nov 12:00 | MAIN | BUY | -1.00 | 0.1 | -1.00 |
| 44 | 10 Nov 15:45 | MAIN | BUY | -1.00 | 0.4 | -1.00 |
| 45 | 12 Nov 12:10 | FVG | SELL | -1.00 | 0.0 | -1.00 |
| 46 | 12 Nov 18:10 | FVG | SELL | -1.00 | 0.6 | -1.00 |
| 47 | 13 Nov 03:45 | FVG | SELL | +2.00 | 2.0 | +2.00 |
| 48 | 13 Nov 18:05 | MAIN | BUY | +2.52 | 2.6 | +1.91 |
| 49 | 16 Nov 03:10 | MAIN | BUY | -1.00 | 1.0 | -1.00 |
| 50 | 16 Nov 11:10 | FVG | SELL | +1.96 | 2.4 | +1.96 |
| 51 | 16 Nov 16:45 | MAIN | SELL | -1.00 | 0.2 | -1.00 |
| 52 | 17 Nov 15:45 | MAIN | BUY | +1.50 | 1.6 | +1.40 |
| 53 | 17 Nov 18:05 | MAIN | SELL | +1.51 | 1.9 | +1.40 |
| 54 | 19 Nov 19:35 | FVG | SELL | +2.00 | 2.1 | +2.00 |
| 55 | 24 Nov 08:45 | MAIN | BUY | -1.00 | 0.8 | -1.00 |
| 56 | 24 Nov 10:35 | MAIN | BUY | +1.84 | 1.9 | +1.57 |
| 57 | 25 Nov 04:40 | MAIN | SELL | +1.50 | 1.9 | +1.40 |
| 58 | 25 Nov 09:50 | FVG | SELL | +2.00 | 2.8 | +2.00 |
| 59 | 30 Nov 04:00 | FVG | BUY | -1.00 | 0.3 | -1.00 |
| 60 | 01 Dec 06:05 | MAIN | SELL | -1.00 | 1.5 | +0.65 |
| 61 | 01 Dec 13:50 | MAIN | SELL | -1.00 | 0.6 | -1.00 |
| 62 | 03 Dec 03:15 | FVG | SELL | -1.00 | 0.2 | -1.00 |
| 63 | 03 Dec 05:05 | MAIN | SELL | +1.49 | 1.5 | +1.39 |
| 64 | 04 Dec 04:30 | FVG | BUY | -1.00 | 0.2 | -1.00 |
| 65 | 04 Dec 08:15 | MAIN | BUY | -1.00 | 0.3 | -1.00 |
| 66 | 04 Dec 09:05 | MAIN | BUY | -1.00 | 1.1 | -1.00 |
| 67 | 04 Dec 13:30 | FVG | SELL | -1.00 | 1.0 | -1.00 |
| 68 | 08 Dec 01:40 | MAIN | SELL | -1.00 | 1.4 | +0.65 |
| 69 | 08 Dec 16:40 | MAIN | SELL | +1.54 | 1.7 | +1.42 |
| 70 | 14 Dec 12:45 | MAIN | BUY | +1.50 | 1.8 | +1.40 |
| 71 | 15 Dec 04:30 | FVG | SELL | -1.00 | 0.1 | -1.00 |
| 72 | 15 Dec 20:20 | FVG | SELL | +2.00 | 2.1 | +2.00 |
| 73 | 15 Dec 20:30 | MAIN | SELL | +1.45 | 1.5 | +1.38 |
| 74 | 16 Dec 19:50 | FVG | SELL | -1.00 | 1.2 | -1.00 |
| 75 | 16 Dec 22:10 | FVG | SELL | -1.00 | 0.2 | -1.00 |
| 76 | 17 Dec 16:20 | MAIN | BUY | +1.50 | 1.7 | +1.40 |
| 77 | 18 Dec 11:25 | MAIN | BUY | -1.00 | 0.1 | -1.00 |
