# ZoneSweepEA: full trade audit (XAUUSDm, demo)

Read only. Source: MT5 deal and order history, MT5 1H and 5M candles, and the EA's own live logs. All times SAST. R = points won or lost ÷ points from entry to the first stop (swap not included). "Hindsight" notes are not tested rules.

Candles are bid prices. "Best profit" leaves out the first and last 5M candle when taken from candles.

**Audited so far: 84 of 84 trades.**

## Summary

84 trades, 29 Sep to 24 Dec 2026, all closed (none open at the time of the audit). 36 wins, 48 losses (43% win rate), **+16.6R** in total.

| Group | Trades | Wins | Total R |
|---|---|---|---|
| MAIN | 58 | 26 | +12.8 |
| FVG | 26 | 10 | +3.8 |
| Sells | 47 | 23 | +16.3 |
| Buys | 37 | 13 | +0.3 |
| Entered 15:00–24:00 | 34 | 18 | +15.1 |
| Entered 00:00–09:00 | 30 | 11 | +2.0 |
| Entered 09:00–15:00 | 20 | 7 | −0.5 |

### What the winners have in common
- They went right early: the middle winner was only 0.28R against at worst, and 21 of 36 never got 0.5R against.
- They took longer than losers (middle: about 2.4 h against 59 min).
- Many were sells while gold was falling, or came after 15:00.

### What the losers have in common
- They failed fast, and the middle loser was never more than 0.43R ahead.
- Still, 23 of 48 reached +0.5R first and 12 reached +1R.
- In 22 of 48, price reached the original target within 24 hours after the stop.
- The notes often show a buy or sell into a move that was still running.

### What did **not** separate winners from losers
- Stop size against the average 1H candle (0.74 for winners, 0.68 for losers).
- Trading with or against the 1H trend: both ended positive.
- Re-entering the same direction within 3 h of a loss: 11 trades, 5 wins, +2.5R.

### The 3 biggest problems
1. **Profit given back.** 12 losses were at least 1R ahead first. Break-even stops were tested earlier on longer data and did not hold up, so test any change before using it.
2. **Buying into a falling market.** Buys made +0.3R from 37 trades; sells made +16.3R from 47. Gold fell a long way in this period, so this may be the market and not a lasting flaw.
3. **Right idea, stopped first.** 22 losses saw the target afterwards. This does not prove wider stops are better: they also make every loss that stays wrong bigger in money or force a smaller size.

**Also check:** trades 34 and 35 are the same buy opened twice in the same second. Make sure only one copy of the EA is running.

### Limits of this audit
- Three months on a demo account. The groups are small and these are patterns, not proven rules.
- 7 trades have no zone details in the EA log: 1, 33, 34, 37, 58, 78, 81.
- "Best profit" comes from the EA's tick log where it exists, otherwise from 5M candles (approximate).
- News is only what the EA logged near the entry.

## Trade by trade

### #1 · Tue 29 Sep 2026 16:35 · MAIN SELL
1. Entry 4168.00 · SL 4176.27 · TP 4153.06 · **+1.81R** (TP, closed 29 Sep 17:26, held 51 min)
2. **Before:** After a long fall over the previous days (about 4300 to 4125), gold climbed all day to 4165 and was spiking at the top of its 24 h range. _(1H: +12 in 4 h, +3 in 24 h; 24 h range 4111–4165; 1H trend down.)_
3. **Why the EA entered:** The zone used is not recorded (no EA log entry with zone details for this trade). The order comment is `ZoneSweep`.
4. **Right or wrong:** Right. A short against that bounce with the 1H trend down. It chopped for about half an hour, up to 0.55R against, then dropped to target.
5. **Best profit reached:** 1.81R (from 5m candles). Worst: 0.55R against.
6. **Better (hindsight):** Nothing. Price later ran 6R the other way, so taking the fixed target was good.

### #2 · Wed 30 Sep 2026 17:05 · MAIN BUY
1. Entry 4167.49 · SL 4160.89 · TP 4182.60 · **-1.00R** (SL, closed 30 Sep 17:06, held 1 min)
2. **Before:** Gold had jumped to 4219 and then fallen fast, more than 50 points in two hours, into the old swing low. Oil stock data came out 35 min before. _(1H: -19 in 4 h, +8 in 24 h; 24 h range 4142–4219; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4165.47 (candle 30 Sep 07:00, 10 h old, strength 2.7 ATR). Price swept $3.58 past it and a 5M candle closed back, 5 candles after the touch. News: EIA Crude Oil Stocks Change 35 min before entry.
4. **Right or wrong:** Wrong. It bought while the drop was still fast and was stopped within a minute or two. Price reached the target later.
5. **Best profit reached:** 0.11R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Waiting for the fall to stop (more than one 5m close) before buying. The stop of $6.60 was small against an average 1H candle of $17.

### #3 · Thu 01 Oct 2026 03:00 · MAIN BUY
1. Entry 4145.27 · SL 4138.07 · TP 4160.27 · **+2.08R** (TP, closed 01 Oct 03:09, held 9 min)
2. **Before:** A two-day slide of about 40 points; the hour before made a new low at 4139. _(1H: -11 in 4 h, -40 in 24 h; 24 h range 4139–4219; 1H trend down.)_
3. **Why the EA entered:** 1H swing low at 4142.16 (candle 29 Sep 19:00, 32 h old, strength 3.4 ATR). Price swept $3.09 past it and a 5M candle closed back, 8 candles after the touch.
4. **Right or wrong:** Right, and very fast: it swept the low and reached target in about 9 minutes with almost no drawdown.
5. **Best profit reached:** 2.08R (from EA tick log). Worst: 0.05R against.
6. **Better (hindsight):** Nothing on entry. Price went on to 6.6R after exit, so a runner would have earned more.

### #4 · Thu 01 Oct 2026 03:30 · MAIN SELL
1. Entry 4159.64 · SL 4165.75 · TP 4144.56 · **-1.00R** (SL, closed 01 Oct 05:08, held 1.6 h)
2. **Before:** Downtrend; gold had just bounced 20 points in half an hour off the 4139 low into the old swing high. _(1H: -11 in 4 h, -40 in 24 h; 24 h range 4139–4219; 1H trend down.)_
3. **Why the EA entered:** 1H swing high at 4160.60 (candle 01 Oct 00:00, 4 h old, strength 1.5 ATR). Price swept $4.15 past it and a 5M candle closed back, 4 candles after the touch.
4. **Right or wrong:** Mostly unlucky. It reached +1.33R, then turned and hit the tight $6 stop. Price later fell to the target.
5. **Best profit reached:** 1.33R (from EA tick log). Worst: 1.02R against.
6. **Better (hindsight):** A wider stop. Moving the stop to entry after +1R would have saved the loss.

### #5 · Fri 02 Oct 2026 03:30 · MAIN BUY
1. Entry 4150.04 · SL 4132.58 · TP 4176.08 · **+1.49R** (TP, closed 02 Oct 05:31, held 2.0 h)
2. **Before:** A sharp 30-point drop in the last hour from 4183 back into the previous day's swing low; no clear trend. _(1H: -23 in 4 h, -2 in 24 h; 24 h range 4139–4193; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4148.85 (candle 01 Oct 10:00, 18 h old, strength 2.6 ATR). Price swept $15.27 past it and a 5M candle closed back, 5 candles after the touch.
4. **Right or wrong:** Right. A deep $15 sweep, a short wait for the close back, and a clean climb to target in two hours.
5. **Best profit reached:** 1.49R (from EA tick log). Worst: 0.27R against.
6. **Better (hindsight):** Nothing. Price went on further (4.5R), a runner case.

### #6 · Fri 02 Oct 2026 04:15 · FVG SELL
1. Entry 4154.14 · SL 4177.96 · TP 4106.05 · **-1.00R** (SL, closed 02 Oct 05:57, held 1.7 h)
2. **Before:** Just after the drop in trade 5: gold had fallen 45 points and was starting to recover. _(1H: -26 in 4 h, +6 in 24 h; 24 h range 4134–4193; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 4154.77–4176.96 (candle 02 Oct 03:00, 1 h old). A 5M candle closed back out, 3 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. It sold the gap left by the drop while price was already turning back up. It never showed any profit.
5. **Best profit reached:** 0.03R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip: the sharp fall had already been bought. The gap was only about 1 hour old and the trade was against that fresh bounce.

### #7 · Fri 02 Oct 2026 06:35 · MAIN SELL
1. Entry 4186.23 · SL 4192.16 · TP 4171.23 · **-1.00R** (SL, closed 02 Oct 07:11, held 36 min)
2. **Before:** Gold had rallied about 40 points in two hours up to the previous day's swing high; no clear trend. _(1H: -4 in 4 h, +17 in 24 h; 24 h range 4134–4193; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 4187.85 (candle 01 Oct 14:00, 17 h old, strength 2.3 ATR). Price swept $3.31 past it and a 5M candle closed back, 4 candles after the touch.
4. **Right or wrong:** Partly right. It fell 0.84R first, then came back and hit the $6 stop. Price later fell far past the target.
5. **Best profit reached:** 0.84R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** A stop wider than $6 on a day when an average 1H candle was $17.
_Missing data: Only 189 5m candles after the close._

### #8 · Fri 02 Oct 2026 19:10 · FVG SELL
1. Entry 4137.87 · SL 4156.17 · TP 4101.27 · **-1.00R** (SL, closed 05 Oct 02:23, held 2.3 days)
2. **Before:** A violent day: a spike to 4229, then a crash of about 100 points to 4125 before this entry. _(1H: -79 in 4 h, -31 in 24 h; 24 h range 4125–4229; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 4141.15–4155.17 (candle 02 Oct 18:00, 1 h old). A 5M candle closed back out, 2 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. It sold near the bottom of the range after the crash, drifted all evening and was stopped after the weekend.
5. **Best profit reached:** 0.43R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip entries near the low of a crash, and avoid holding over the weekend.
_Missing data: No 5m candles for 2945 min during the trade (market closed)._

### #9 · Mon 05 Oct 2026 06:45 · MAIN BUY
1. Entry 4133.54 · SL 4123.31 · TP 4148.89 · **+1.50R** (TP, closed 05 Oct 08:12, held 87 min)
2. **Before:** Sideways to soft; a quick dip from 4160 to 4126 into the swing low shortly before entry. _(1H: +1 in 4 h, -23 in 24 h; 24 h range 4125–4229; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4132.41 (candle 05 Oct 00:00, 7 h old, strength 1.6 ATR). Price swept $8.10 past it and a 5M candle closed back, 5 candles after the touch.
4. **Right or wrong:** Right. An $8 sweep, close back, and a steady climb to target in about 90 minutes.
5. **Best profit reached:** 1.52R (from EA tick log). Worst: 0.36R against.
6. **Better (hindsight):** Nothing. Price reached 3.6R later.

### #10 · Mon 05 Oct 2026 17:05 · FVG SELL
1. Entry 4143.86 · SL 4154.50 · TP 4122.58 · **+2.00R** (TP, closed 06 Oct 04:34, held 11.5 h)
2. **Before:** Down about 44 points on the day, with a bounce to 4170 that failed; US services data 65 min before. _(1H: -15 in 4 h, -44 in 24 h; 24 h range 4124–4197; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 4148.21–4153.50 (candle 05 Oct 16:00, 1 h old). A 5M candle closed back out, 1 candles after price entered; 4H trend filter said up. News: ISM Non-Manufacturing PMI 65 min before entry.
4. **Right or wrong:** Right. It moved 1.9R in its favour early, came all the way back, then reached the 2R target overnight.
5. **Best profit reached:** 2.07R (from EA tick log). Worst: 0.81R against.
6. **Better (hindsight):** Nothing needed. Banking part at +1.7R would have cut the long wait but earned less.
_Missing data: No 5m candles for 65 min during the trade (market closed)._

### #11 · Wed 07 Oct 2026 04:30 · MAIN BUY
1. Entry 4147.13 · SL 4139.20 · TP 4162.13 · **-1.00R** (SL, closed 07 Oct 05:13, held 43 min)
2. **Before:** Gold had fallen steadily from 4184 the evening before to 4145, pausing just above the old swing low. _(1H: -17 in 4 h, -4 in 24 h; 24 h range 4104–4184; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4143.59 (candle 06 Oct 16:00, 12 h old, strength 2.8 ATR). Price swept $3.39 past it and a 5M candle closed back, 4 candles after the touch.
4. **Right or wrong:** Wrong. It barely showed a profit (0.24R) and the fall simply continued, 10R further after the stop.
5. **Best profit reached:** 0.24R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip: no bounce or turn had formed, only a small pause in a steady fall.

### #12 · Wed 07 Oct 2026 12:40 · MAIN BUY
1. Entry 4116.21 · SL 4107.94 · TP 4131.21 · **-1.00R** (SL, closed 07 Oct 14:25, held 1.8 h)
2. **Before:** A one-way slide all morning from about 4170 to 4116, at the very bottom of the 24 h range with the 1H trend down. _(1H: -9 in 4 h, -36 in 24 h; 24 h range 4116–4184; 1H trend down.)_
3. **Why the EA entered:** 1H swing low at 4113.21 (candle 06 Oct 08:00, 29 h old, strength 4.5 ATR). Price swept $4.27 past it and a 5M candle closed back, 1 candles after the touch.
4. **Right or wrong:** Unlucky in part: it reached +0.99R, then one very large 5m move went through the stop. Price reached the target later.
5. **Best profit reached:** 0.99R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** Banking part near +1R. Otherwise it was a buy against a strong slide and skipping would also have been reasonable.

### #13 · Wed 07 Oct 2026 16:05 · FVG SELL
1. Entry 4095.33 · SL 4115.83 · TP 4054.32 · **-1.00R** (SL, closed 07 Oct 19:07, held 3.0 h)
2. **Before:** A crash from 4124 to 4066 in one hour, then a bounce to 4098. EIA oil data was due 25 min after entry. _(1H: -21 in 4 h, -72 in 24 h; 24 h range 4066–4184; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 4099.45–4114.83 (candle 07 Oct 15:00, 1 h old). A 5M candle closed back out, 1 candles after price entered; 4H trend filter said up. News: EIA Crude Oil Stocks Change 25 min after entry.
4. **Right or wrong:** Wrong. It sold after most of the move had already happened and never got more than 0.10R.
5. **Best profit reached:** 0.10R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip right after a crash; wait for the range to settle and past the data.

### #14 · Thu 08 Oct 2026 03:10 · MAIN SELL
1. Entry 4125.80 · SL 4136.06 · TP 4110.61 · **-1.00R** (SL, closed 08 Oct 03:47, held 37 min)
2. **Before:** Quiet night around 4101–4120, then a quick jump to 4130 through the old swing high; 1H trend down. _(1H: +16 in 4 h, -49 in 24 h; 24 h range 4066–4170; 1H trend down.)_
3. **Why the EA entered:** 1H swing high at 4127.00 (candle 07 Oct 19:00, 8 h old, strength 2.0 ATR). Price swept $8.06 past it and a 5M candle closed back, 1 candles after the touch.
4. **Right or wrong:** Early. It reached +0.68R, then price pushed higher and stopped it in 37 min before falling.
5. **Best profit reached:** 0.68R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** A stop with more room, or waiting until the jump had stopped. The next signal (trade 15) caught the move.

### #15 · Thu 08 Oct 2026 04:50 · MAIN SELL
1. Entry 4137.32 · SL 4144.40 · TP 4122.32 · **+2.12R** (TP, closed 08 Oct 07:51, held 3.0 h)
2. **Before:** A 30-point rise over a few hours to 4143, near the top of the range. _(1H: +23 in 4 h, -24 in 24 h; 24 h range 4066–4156; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 4139.64 (candle 07 Oct 09:00, 20 h old, strength 6.0 ATR). Price swept $3.76 past it and a 5M candle closed back, 6 candles after the touch.
4. **Right or wrong:** Right. It was patient work: about three hours of chop with up to 0.70R against, then the target.
5. **Best profit reached:** 2.12R (from EA tick log). Worst: 0.70R against.
6. **Better (hindsight):** Nothing.

### #16 · Thu 08 Oct 2026 09:20 · FVG SELL
1. Entry 4126.13 · SL 4131.84 · TP 4115.79 · **-1.00R** (SL, closed 08 Oct 10:25, held 65 min)
2. **Before:** Gold had dropped from 4143 to 4114 and was pulling back up into the gap left by the drop. _(1H: -12 in 4 h, -7 in 24 h; 24 h range 4066–4143; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 4126.82–4130.84 (candle 08 Oct 08:00, 1 h old). A 5M candle closed back out, 4 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Partly right. It reached +1.39R, short of its target, then reversed to the stop. Price fell to the target later.
5. **Best profit reached:** 1.39R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** Moving the stop to entry after +1R would have saved the loss.

### #17 · Thu 08 Oct 2026 16:40 · MAIN SELL
1. Entry 4131.00 · SL 4141.29 · TP 4115.56 · **+1.50R** (TP, closed 08 Oct 17:14, held 34 min)
2. **Before:** A recovery day; gold pushed up to 4140 in the last half hour into the old swing high. Jobless claims had come out 130 min before. _(1H: +7 in 4 h, +43 in 24 h; 24 h range 4082–4143; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 4133.01 (candle 08 Oct 10:00, 7 h old, strength 1.5 ATR). Price swept $7.28 past it and a 5M candle closed back, 9 candles after the touch. News: Initial Jobless Claims 130 min before entry.
4. **Right or wrong:** Right. A clean rejection, target in 34 minutes with almost no drawdown.
5. **Best profit reached:** 1.52R (from EA tick log). Worst: 0.06R against.
6. **Better (hindsight):** Nothing.

### #18 · Thu 08 Oct 2026 18:10 · MAIN BUY
1. Entry 4110.38 · SL 4104.18 · TP 4125.26 · **+2.40R** (TP, closed 08 Oct 18:17, held 7 min)
2. **Before:** A slide from 4140 to 4109 over two hours, into the old swing low. A bond auction followed 50 min later. _(1H: -13 in 4 h, +8 in 24 h; 24 h range 4099–4143; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4109.77 (candle 08 Oct 12:00, 6 h old, strength 2.0 ATR). Price swept $4.59 past it and a 5M candle closed back, 1 candles after the touch. News: 30-Year Bond Auction 50 min after entry.
4. **Right or wrong:** Right, and excellent: 2.4R in 7 minutes. Price then ran to 15.7R.
5. **Best profit reached:** 2.41R (from EA tick log). Worst: 0.21R against.
6. **Better (hindsight):** Nothing on entry. A runner part would have been worth far more.

### #19 · Thu 08 Oct 2026 19:25 · MAIN SELL
1. Entry 4136.55 · SL 4146.91 · TP 4121.31 · **+1.47R** (TP, closed 08 Oct 20:34, held 69 min)
2. **Before:** A sharp bounce from 4105, spiking to 4143 into a swing high at the top of the range. _(1H: +5 in 4 h, +18 in 24 h; 24 h range 4100–4143; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 4140.29 (candle 08 Oct 16:00, 3 h old, strength 2.4 ATR). Price swept $5.62 past it and a 5M candle closed back, 1 candles after the touch. News: 30-Year Bond Auction 25 min before entry.
4. **Right or wrong:** Right. It held in profit nearly all the way, 1.5R in about an hour.
5. **Best profit reached:** 1.48R (from EA tick log). Worst: 0.07R against.
6. **Better (hindsight):** Nothing.

### #20 · Fri 09 Oct 2026 14:55 · FVG BUY
1. Entry 4170.04 · SL 4149.61 · TP 4211.25 · **+2.02R** (TP, closed 12 Oct 03:00, held 2.5 days)
2. **Before:** A strong rally to 4207 that morning, then a slow pullback into the gap; 1H trend up. _(1H: -12 in 4 h, +61 in 24 h; 24 h range 4105–4207; 1H trend up.)_
3. **Why the EA entered:** Retest of a 1H gap 4150.61–4169.65 (candle 09 Oct 04:00, 11 h old). A 5M candle closed back out, 119 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Right. With the trend. It moved +1.1R quickly, then waited through the weekend for the 2R target.
5. **Best profit reached:** 2.02R (from EA tick log). Worst: 0.08R against.
6. **Better (hindsight):** Nothing on entry. Holding over the weekend carried gap risk; it worked this time.
_Missing data: No 5m candles for 2945 min during the trade (market closed)._

### #21 · Mon 12 Oct 2026 07:35 · MAIN BUY
1. Entry 4185.89 · SL 4178.30 · TP 4200.97 · **-1.00R** (SL, closed 12 Oct 10:09, held 2.6 h)
2. **Before:** A spike to 4217 overnight, then a steady drift back down into the old swing low; 1H trend up. _(1H: -14 in 4 h, +17 in 24 h; 24 h range 4168–4217; 1H trend up.)_
3. **Why the EA entered:** 1H swing low at 4184.72 (candle 12 Oct 00:00, 8 h old, strength 2.7 ATR). Price swept $5.42 past it and a 5M candle closed back, 2 candles after the touch.
4. **Right or wrong:** Wrong in the end. It got to +0.93R, chopped for over two hours, then broke down.
5. **Best profit reached:** 0.93R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Taking part near +0.9R. No clear flaw at entry.

### #22 · Thu 15 Oct 2026 05:10 · MAIN SELL
1. Entry 4155.12 · SL 4162.72 · TP 4140.12 · **+1.97R** (TP, closed 15 Oct 07:30, held 2.3 h)
2. **Before:** A big rally of about 80 points from 4073 to 4161 in under half a day, stalling under a swing high. _(1H: +53 in 4 h, +5 in 24 h; 24 h range 4073–4170; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 4155.80 (candle 14 Oct 14:00, 15 h old, strength 5.9 ATR). Price swept $5.92 past it and a 5M candle closed back, 2 candles after the touch.
4. **Right or wrong:** Right. The rejection held and it reached 2R in a bit over two hours.
5. **Best profit reached:** 2.00R (from EA tick log). Worst: 0.20R against.
6. **Better (hindsight):** Nothing.

### #23 · Fri 16 Oct 2026 15:00 · FVG BUY
1. Entry 4166.95 · SL 4159.68 · TP 4181.49 · **-1.00R** (SL, closed 16 Oct 15:18, held 18 min)
2. **Before:** A slow pullback from 4192 down into a morning gap; 1H trend up. Price had sat in the gap area for a long time (108 candles). _(1H: -22 in 4 h, +22 in 24 h; 24 h range 4130–4192; 1H trend up.)_
3. **Why the EA entered:** Retest of a 1H gap 4160.68–4163.02 (candle 16 Oct 05:00, 10 h old). A 5M candle closed back out, 108 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong on the stop: one sharp drop took the $7 stop within 18 minutes. Price reached the target later.
5. **Best profit reached:** 0.54R (from EA tick log). Worst: 1.03R against.
6. **Better (hindsight):** A wider stop, or skipping a gap that price had been leaning on for hours.
_Missing data: Only 92 5m candles after the close._

### #24 · Fri 16 Oct 2026 15:40 · MAIN BUY
1. Entry 4173.38 · SL 4153.65 · TP 4202.82 · **-1.00R** (SL, closed 19 Oct 15:42, held 3.0 days)
2. **Before:** Right after trade 23 stopped: a second fast drop to about 4156, then a bounce; 1H trend up. _(1H: -22 in 4 h, +22 in 24 h; 24 h range 4130–4192; 1H trend up.)_
3. **Why the EA entered:** 1H swing low at 4168.64 (candle 16 Oct 08:00, 8 h old, strength 1.7 ATR). Price swept $13.99 past it and a 5M candle closed back, 8 candles after the touch.
4. **Right or wrong:** Partly right. It reached +1.30R early, short of target, then sat through the weekend and stopped on Monday.
5. **Best profit reached:** 1.30R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** Moving the stop to entry after +1R, or not holding over the weekend.
_Missing data: No 5m candles for 2945 min during the trade (market closed)._

### #25 · Mon 19 Oct 2026 15:50 · MAIN BUY
1. Entry 4151.47 · SL 4142.20 · TP 4166.47 · **-1.00R** (SL, closed 19 Oct 17:40, held 1.8 h)
2. **Before:** Lower highs all day, sliding from 4185 to below the 24 h low. The swing level used was 85 hours old. _(1H: -9 in 4 h, -10 in 24 h; 24 h range 4155–4199; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4147.06 (candle 16 Oct 03:00, 85 h old, strength 3.2 ATR). Price swept $3.87 past it and a 5M candle closed back, 0 candles after the touch.
4. **Right or wrong:** Wrong. It bought into a steady slide and reached only 0.43R.
5. **Best profit reached:** 0.43R (from EA tick log). Worst: 1.02R against.
6. **Better (hindsight):** Skip: old level, and no sign the slide had stopped.

### #26 · Mon 19 Oct 2026 18:15 · MAIN BUY
1. Entry 4144.31 · SL 4137.77 · TP 4159.31 · **-1.00R** (SL, closed 19 Oct 18:48, held 33 min)
2. **Before:** Same day, the slide continued to 4140. This was a second buy against it, on a level 96 hours old, after price had lingered there. _(1H: -20 in 4 h, -44 in 24 h; 24 h range 4140–4191; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4143.71 (candle 15 Oct 18:00, 96 h old, strength 2.3 ATR). Price swept $4.94 past it and a 5M candle closed back, 29 candles after the touch.
4. **Right or wrong:** Wrong. It never moved in favour (0.08R).
5. **Best profit reached:** 0.08R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** Skip a second buy while the slide that beat the first is still running.

### #27 · Tue 20 Oct 2026 16:40 · MAIN SELL
1. Entry 4147.56 · SL 4156.49 · TP 4132.56 · **+1.68R** (TP, closed 20 Oct 17:33, held 53 min)
2. **Before:** A sharp 35-point jump in the half hour before entry, up into yesterday's swing high; 1H trend down. _(1H: +15 in 4 h, -34 in 24 h; 24 h range 4112–4167; 1H trend down.)_
3. **Why the EA entered:** 1H swing high at 4149.56 (candle 19 Oct 20:00, 21 h old, strength 2.8 ATR). Price swept $5.93 past it and a 5M candle closed back, 2 candles after the touch.
4. **Right or wrong:** Right. With the trend, a quick rejection, target in under an hour. Price went on to 4.6R.
5. **Best profit reached:** 1.68R (from EA tick log). Worst: 0.74R against.
6. **Better (hindsight):** Nothing.

### #28 · Wed 21 Oct 2026 14:30 · MAIN SELL
1. Entry 4131.34 · SL 4142.93 · TP 4113.96 · **+1.50R** (TP, closed 21 Oct 20:59, held 6.5 h)
2. **Before:** Quiet range 4110–4130, then a push up to 4141 through the old swing high. EIA oil data was due 2 h after entry. _(1H: +16 in 4 h, +19 in 24 h; 24 h range 4106–4155; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 4131.78 (candle 21 Oct 00:00, 14 h old, strength 2.0 ATR). Price swept $10.15 past it and a 5M candle closed back, 13 candles after the touch. News: EIA Crude Oil Stocks Change 120 min after entry.
4. **Right or wrong:** Right in the end, after more than six hours of chop with up to 0.87R against.
5. **Best profit reached:** 1.52R (from EA tick log). Worst: 0.87R against.
6. **Better (hindsight):** Nothing on the result. The wait was long because the market was flat.

### #29 · Wed 21 Oct 2026 21:05 · MAIN BUY
1. Entry 4112.37 · SL 4103.71 · TP 4127.37 · **+1.73R** (TP, closed 21 Oct 21:30, held 25 min)
2. **Before:** A sharp 25-point drop in the last few minutes from 4138 into the morning swing low. _(1H: -17 in 4 h, -11 in 24 h; 24 h range 4106–4142; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4110.77 (candle 21 Oct 08:00, 13 h old, strength 2.4 ATR). Price swept $6.06 past it and a 5M candle closed back, 0 candles after the touch.
4. **Right or wrong:** Right. A fast bounce, 1.73R in 25 minutes.
5. **Best profit reached:** 1.73R (from EA tick log). Worst: 0.33R against.
6. **Better (hindsight):** Nothing.

### #30 · Thu 22 Oct 2026 08:10 · FVG SELL
1. Entry 4091.98 · SL 4109.27 · TP 4057.41 · **+2.00R** (TP, closed 22 Oct 15:45, held 7.6 h)
2. **Before:** A heavy fall from 4142 to 4067 overnight, then a bounce back into the gap it left. _(1H: -26 in 4 h, -25 in 24 h; 24 h range 4067–4142; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 4093.32–4108.27 (candle 22 Oct 06:00, 2 h old). A 5M candle closed back out, 14 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Right. It chopped for hours, then fell to the 2R target the same afternoon. Price went on to 6R.
5. **Best profit reached:** 2.14R (from EA tick log). Worst: 0.65R against.
6. **Better (hindsight):** Nothing.

### #31 · Mon 26 Oct 2026 09:20 · MAIN SELL
1. Entry 4004.47 · SL 4020.27 · TP 3980.78 · **-1.00R** (SL, closed 26 Oct 10:51, held 1.5 h)
2. **Before:** A large fall over several days (4090 to under 4000), then a bounce to 4019 in the morning. _(1H: +7 in 4 h, -15 in 24 h; 24 h range 3975–4034; 1H trend down.)_
3. **Why the EA entered:** 1H swing high at 4004.22 (candle 26 Oct 00:00, 9 h old, strength 1.7 ATR). Price swept $15.05 past it and a 5M candle closed back, 51 candles after the touch.
4. **Right or wrong:** Wrong. It sold the old swing low-high area while the bounce was holding; it never showed any profit.
5. **Best profit reached:** 0.00R (from EA tick log). Worst: 1.02R against.
6. **Better (hindsight):** Skip: price had already spent about four hours past the level (51 candles), so it was not rejecting it.

### #32 · Mon 26 Oct 2026 16:15 · MAIN BUY
1. Entry 4005.41 · SL 3987.59 · TP 4032.13 · **+1.50R** (TP, closed 27 Oct 15:37, held 23.4 h)
2. **Before:** A sharp drop from 4016 to 3989 in the hour before, against a 1H downtrend. _(1H: -25 in 4 h, -33 in 24 h; 24 h range 3975–4034; 1H trend down.)_
3. **Why the EA entered:** 1H swing low at 4003.26 (candle 26 Oct 09:00, 7 h old, strength 1.7 ATR). Price swept $14.67 past it and a 5M candle closed back, 8 candles after the touch.
4. **Right or wrong:** Right, but slow. It was in profit early, fell back to near the stop and took almost a full day to reach target.
5. **Best profit reached:** 1.50R (from EA tick log). Worst: 0.92R against.
6. **Better (hindsight):** Nothing needed. Taking +1.4R in the first two hours would have cut the wait and earned about the same.
_Missing data: No 5m candles for 65 min during the trade (market closed)._

### #33 · Wed 28 Oct 2026 10:25 · FVG SELL
1. Entry 4049.55 · SL 4060.43 · TP 4028.14 · **+1.97R** (TP, closed 28 Oct 20:33, held 10.1 h)
2. **Before:** A fall from 4071 to 4028 during the night and morning, then a bounce back up into the gap. _(1H: +2 in 4 h, +44 in 24 h; 24 h range 3989–4071; 1H trend up.)_
3. **Why the EA entered:** The zone used is not recorded (no EA log entry with zone details for this trade). The order comment is `ZS_FVG`.
4. **Right or wrong:** Right, with almost no loss at any point on the candle measure; 10 hours to the 2R target.
5. **Best profit reached:** 1.97R (from 5m candles; the EA log says 0.00R, probably because it did not track the whole trade). Worst: 0.00R against.
6. **Better (hindsight):** Nothing. The wait was long because the average 1H candle was only about $9.

### #34 · Wed 28 Oct 2026 17:15 · MAIN BUY
1. Entry 4043.93 · SL 4035.71 · TP 4059.04 · **-1.00R** (SL, closed 28 Oct 18:02, held 47 min)
2. **Before:** Same moment as trade 35: a slide from 4060 to 4037 over three hours. _(1H: -3 in 4 h, +12 in 24 h; 24 h range 4024–4071; 1H trend no clear trend.)_
3. **Why the EA entered:** The zone used is not recorded (no EA log entry with zone details for this trade). The order comment is `ZS_MAIN`.
4. **Right or wrong:** Wrong. This is a second copy of the same buy opened at the same second, with smaller size.
5. **Best profit reached:** 0.31R (from 5m candles; the EA log says 0.00R, probably because it did not track the whole trade). Worst: 1.00R against.
6. **Better (hindsight):** Only one order per signal. Check that the EA is not running twice.

### #35 · Wed 28 Oct 2026 17:15 · MAIN BUY
1. Entry 4043.93 · SL 4035.71 · TP 4059.04 · **-1.00R** (SL, closed 28 Oct 18:02, held 47 min)
2. **Before:** A slide from 4060 to 4037, then a small bounce into the old swing low. EIA oil data was 45 min before. _(1H: -3 in 4 h, +12 in 24 h; 24 h range 4024–4071; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4042.85 (candle 28 Oct 13:00, 4 h old, strength 1.7 ATR). Price swept $6.13 past it and a 5M candle closed back, 9 candles after the touch. News: EIA Crude Oil Stocks Change 45 min before entry.
4. **Right or wrong:** Unlucky in part: little profit (0.31R), then stopped; price later went to target and beyond.
5. **Best profit reached:** 0.31R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** A wider stop (this one was $8 with a $11 average candle).

### #36 · Thu 29 Oct 2026 09:10 · MAIN BUY
1. Entry 4036.70 · SL 4021.14 · TP 4060.03 · **-1.00R** (SL, closed 29 Oct 10:45, held 1.6 h)
2. **Before:** A violent night (4083 to 4022) and a slow lift from the low into the old level. _(1H: -13 in 4 h, +4 in 24 h; 24 h range 4022–4083; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4036.00 (candle 29 Oct 03:00, 6 h old, strength 1.8 ATR). Price swept $13.85 past it and a 5M candle closed back, 35 candles after the touch.
4. **Right or wrong:** Wrong. It bought after price had hung at the level for about three hours and never gained more than 0.07R.
5. **Best profit reached:** 0.07R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip: no quick rejection.

### #37 · Fri 30 Oct 2026 10:05 · MAIN BUY
1. Entry 3984.61 · SL 3964.01 · TP 4015.50 · **-1.00R** (SL, closed 30 Oct 13:55, held 3.8 h)
2. **Before:** A two-day fall of about 60 points with a fresh drop to 3965 in the last hour; 1H trend down. _(1H: -19 in 4 h, -60 in 24 h; 24 h range 3965–4039; 1H trend down.)_
3. **Why the EA entered:** The zone used is not recorded (no EA log entry with zone details for this trade). The order comment is `ZS_MAIN`.
4. **Right or wrong:** Wrong direction in the end. It reached +0.71R in the first hour, then rolled over.
5. **Best profit reached:** 0.71R (from 5m candles; the EA log says 0.00R, probably because it did not track the whole trade). Worst: 1.00R against.
6. **Better (hindsight):** Skip buys that fight a fresh downtrend, or take part near +0.7R.
_Missing data: Only 108 5m candles after the close._

### #38 · Fri 06 Nov 2026 10:00 · MAIN BUY
1. Entry 4055.19 · SL 4034.60 · TP 4086.07 · **-1.24R** (SL, closed 06 Nov 15:30, held 5.5 h)
2. **Before:** A large fall from 4138 to 4036, then a small recovery. _(1H: +11 in 4 h, -72 in 24 h; 24 h range 4036–4138; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4055.15 (candle 04 Nov 21:00, 37 h old, strength 4.4 ATR). Price swept $19.55 past it and a 5M candle closed back, 58 candles after the touch.
4. **Right or wrong:** Partly right: it was +1.26R at best, short of target. A sharp move around 15:30 jumped past the stop, costing 1.24R.
5. **Best profit reached:** 1.26R (from EA tick log). Worst: 1.29R against.
6. **Better (hindsight):** Protecting the stop after +1R, and being flat before the 15:30 Friday data time.
_Missing data: Only 101 5m candles after the close._

### #39 · Mon 09 Nov 2026 03:10 · MAIN SELL
1. Entry 4106.61 · SL 4111.39 · TP 4091.46 · **-1.00R** (SL, closed 09 Nov 03:12, held 2 min)
2. **Before:** A sudden 50-point jump in the hour before, to the very top of the 24 h range. _(1H: +42 in 4 h, +19 in 24 h; 24 h range 4027–4107; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 4106.99 (candle 06 Nov 02:00, 73 h old, strength 3.0 ATR). Price swept $3.40 past it and a 5M candle closed back, 1 candles after the touch.
4. **Right or wrong:** Wrong on the stop: the stop was under $5 while an average 1H candle was $19, and it was hit in 2 minutes. Price later fell to target.
5. **Best profit reached:** 0.50R (from EA tick log). Worst: 1.02R against.
6. **Better (hindsight):** Never sell into a spike that is still moving; need a stop sized to the volatility.

### #40 · Mon 09 Nov 2026 05:25 · FVG BUY
1. Entry 4120.32 · SL 4105.45 · TP 4150.07 · **-1.00R** (SL, closed 09 Nov 09:04, held 3.6 h)
2. **Before:** Right after that jump: gold ran to 4134 and started to pull back; the buy came in the gap it left. _(1H: +49 in 4 h, +61 in 24 h; 24 h range 4027–4134; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 4106.45–4119.16 (candle 09 Nov 04:00, 1 h old). A 5M candle closed back out, 5 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. It reached +0.83R, then the whole spike was given back.
5. **Best profit reached:** 0.83R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Taking part near +0.8R. A gap made by a single spike was not a solid support.

### #41 · Mon 09 Nov 2026 21:45 · MAIN SELL
1. Entry 4128.57 · SL 4140.39 · TP 4110.98 · **-1.00R** (SL, closed 09 Nov 22:02, held 17 min)
2. **Before:** A strong day up to 4131, then a drift back and a sudden jump to 4130; 1H trend up. _(1H: -16 in 4 h, +45 in 24 h; 24 h range 4054–4134; 1H trend up.)_
3. **Why the EA entered:** 1H swing high at 4135.85 (candle 05 Nov 16:00, 102 h old, strength 3.1 ATR). Price swept $3.54 past it and a 5M candle closed back, 0 candles after the touch.
4. **Right or wrong:** Wrong. It sold against the 1H trend on a level 102 hours old and was stopped in 17 minutes. Price later fell to target.
5. **Best profit reached:** 0.23R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** Skip a very old level while price is jumping into it; or wait for the jump to stop.

### #42 · Mon 09 Nov 2026 22:45 · MAIN SELL
1. Entry 4137.71 · SL 4149.65 · TP 4119.93 · **+1.49R** (TP, closed 10 Nov 04:32, held 5.8 h)
2. **Before:** Right after trade 41: another push to 4139–4148, the top of the 24 h range. _(1H: +16 in 4 h, +59 in 24 h; 24 h range 4054–4139; 1H trend up.)_
3. **Why the EA entered:** 1H swing high at 4138.23 (candle 05 Nov 13:00, 106 h old, strength 3.5 ATR). Price swept $10.42 past it and a 5M candle closed back, 12 candles after the touch.
4. **Right or wrong:** Right, but it took almost six hours and went 0.76R against first. Against the 1H trend.
5. **Best profit reached:** 1.49R (from EA tick log). Worst: 0.76R against.
6. **Better (hindsight):** Nothing on the result.
_Missing data: No 5m candles for 65 min during the trade (market closed)._

### #43 · Tue 10 Nov 2026 12:00 · MAIN BUY
1. Entry 4087.65 · SL 4079.99 · TP 4102.65 · **-1.00R** (SL, closed 10 Nov 12:19, held 19 min)
2. **Before:** A sharp 30-point drop in the last hour from 4113 to 4081, after a day of lower highs. _(1H: -36 in 4 h, -7 in 24 h; 24 h range 4081–4149; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4084.30 (candle 09 Nov 09:00, 27 h old, strength 2.5 ATR). Price swept $3.32 past it and a 5M candle closed back, 4 candles after the touch.
4. **Right or wrong:** Wrong. It bought straight after the drop and was stopped in 19 minutes; price fell a further 9.7R.
5. **Best profit reached:** 0.12R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip: the drop was still fresh and no base had formed.

### #44 · Tue 10 Nov 2026 15:45 · MAIN BUY
1. Entry 4056.70 · SL 4038.64 · TP 4083.53 · **-1.00R** (SL, closed 10 Nov 16:42, held 57 min)
2. **Before:** The slide continued to 4070, then a spike down to 4044 when CPI data came out 15 minutes before entry. _(1H: -34 in 4 h, -29 in 24 h; 24 h range 4068–4149; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 4054.11 (candle 09 Nov 01:00, 39 h old, strength 4.4 ATR). Price swept $14.47 past it and a 5M candle closed back, 2 candles after the touch. News: CPI m/m 15 min before entry.
4. **Right or wrong:** Wrong. It bought the data spike into a falling market and was stopped within the hour.
5. **Best profit reached:** 0.38R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip for at least an hour after CPI.

### #45 · Thu 12 Nov 2026 12:10 · FVG SELL
1. Entry 3944.71 · SL 3955.77 · TP 3922.03 · **-1.00R** (SL, closed 12 Nov 13:02, held 52 min)
2. **Before:** A collapse of over 100 points in a day; a small bounce to 3944 into the gap. _(1H: -36 in 4 h, -115 in 24 h; 24 h range 3924–4060; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3944.88–3954.77 (candle 12 Nov 11:00, 1 h old). A 5M candle closed back out, 2 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong timing: never in profit, stopped as the bounce ran further. Price later fell to target and well beyond.
5. **Best profit reached:** 0.00R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** A wider stop, or waiting for the bounce to actually turn.

### #46 · Thu 12 Nov 2026 18:10 · FVG SELL
1. Entry 3873.01 · SL 3885.94 · TP 3847.16 · **-1.00R** (SL, closed 12 Nov 20:36, held 2.4 h)
2. **Before:** A further crash to 3852, then a bounce to 3873. EIA oil data was due 50 min after entry. _(1H: -74 in 4 h, -146 in 24 h; 24 h range 3852–4019; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3873.27–3884.94 (candle 12 Nov 17:00, 1 h old). A 5M candle closed back out, 2 candles after price entered; 4H trend filter said up. News: EIA Crude Oil Stocks Change 50 min after entry.
4. **Right or wrong:** Partly right (+0.56R), then the bounce continued and hit the stop.
5. **Best profit reached:** 0.56R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip selling this low after a 150-point fall.

### #47 · Fri 13 Nov 2026 03:45 · FVG SELL
1. Entry 3908.78 · SL 3932.91 · TP 3860.51 · **+2.00R** (TP, closed 16 Nov 03:03, held 3.0 days)
2. **Before:** After the crash, a flat night near 3875–3890, then a lift to 3910 into the gap. _(1H: +1 in 4 h, -93 in 24 h; 24 h range 3852–4001; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3909.20–3931.91 (candle 12 Nov 16:00, 12 h old). A 5M candle closed back out, 117 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Right with the downtrend. Chopped all day and over the weekend before reaching 2R.
5. **Best profit reached:** 2.01R (from EA tick log). Worst: 0.61R against.
6. **Better (hindsight):** Nothing needed; it was slow because price moved sideways.
_Missing data: No 5m candles for 2945 min during the trade (market closed)._

### #48 · Fri 13 Nov 2026 18:05 · MAIN BUY
1. Entry 3872.46 · SL 3866.50 · TP 3887.46 · **+2.52R** (TP, closed 13 Nov 19:38, held 1.6 h)
2. **Before:** A slide from 3906 to 3873 during the day; 1H trend down. PPI data had come out 155 min before. _(1H: -19 in 4 h, +4 in 24 h; 24 h range 3852–3923; 1H trend down.)_
3. **Why the EA entered:** 1H swing low at 3871.94 (candle 12 Nov 23:00, 19 h old, strength 2.7 ATR). Price swept $4.44 past it and a 5M candle closed back, 1 candles after the touch. News: PPI m/m 155 min before entry.
4. **Right or wrong:** Right and strong: 2.52R with a small $6 stop, in about 90 minutes.
5. **Best profit reached:** 2.52R (from EA tick log). Worst: 0.16R against.
6. **Better (hindsight):** Nothing.
_Missing data: Only 52 5m candles after the close._

### #49 · Mon 16 Nov 2026 03:10 · MAIN BUY
1. Entry 3872.95 · SL 3858.86 · TP 3894.55 · **-1.00R** (SL, closed 16 Nov 07:46, held 4.6 h)
2. **Before:** Flat, then a sudden drop from 3894 to 3868 just before entry; 1H trend down. _(1H: +14 in 4 h, +8 in 24 h; 24 h range 3868–3923; 1H trend down.)_
3. **Why the EA entered:** 1H swing low at 3869.26 (candle 13 Nov 23:00, 52 h old, strength 2.1 ATR). Price swept $9.40 past it and a 5M candle closed back, 1 candles after the touch.
4. **Right or wrong:** Partly right: it reached +1.04R, then drifted back and broke down.
5. **Best profit reached:** 1.04R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Moving the stop to entry after +1R.

### #50 · Mon 16 Nov 2026 11:10 · FVG SELL
1. Entry 3864.20 · SL 3867.42 · TP 3857.90 · **+1.96R** (TP, closed 16 Nov 11:27, held 17 min)
2. **Before:** A volatile morning after a drop to 3832, then a slow recovery up into the gap; 1H trend down. _(1H: -7 in 4 h, -37 in 24 h; 24 h range 3832–3906; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3864.89–3866.42 (candle 16 Nov 08:00, 3 h old). A 5M candle closed back out, 26 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Right. A quick rejection, 2R in 17 minutes. The stop was only $3.20.
5. **Best profit reached:** 1.96R (from EA tick log). Worst: 0.27R against.
6. **Better (hindsight):** Nothing.

### #51 · Mon 16 Nov 2026 16:45 · MAIN SELL
1. Entry 3878.58 · SL 3886.52 · TP 3863.58 · **-1.00R** (SL, closed 16 Nov 16:48, held 3 min)
2. **Before:** Recovery from 3832 up into yesterday's swing high, with a fast 18-point push in the last 15 minutes. _(1H: +8 in 4 h, -23 in 24 h; 24 h range 3832–3906; 1H trend down.)_
3. **Why the EA entered:** 1H swing high at 3878.53 (candle 16 Nov 07:00, 10 h old, strength 2.5 ATR). Price swept $6.99 past it and a 5M candle closed back, 1 candles after the touch.
4. **Right or wrong:** Wrong on the stop: under $8 against an $18 average candle, gone in 3 minutes. Price later fell to target.
5. **Best profit reached:** 0.20R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** A stop sized to the volatility, or waiting for the push to stop.

### #52 · Tue 17 Nov 2026 15:45 · MAIN BUY
1. Entry 3846.06 · SL 3835.66 · TP 3861.67 · **+1.50R** (TP, closed 17 Nov 16:04, held 19 min)
2. **Before:** A soft day sliding to 3853, then a sharp drop to 3839 as US retail sales came out. _(1H: -8 in 4 h, -13 in 24 h; 24 h range 3841–3889; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3843.45 (candle 17 Nov 03:00, 13 h old, strength 2.4 ATR). Price swept $6.79 past it and a 5M candle closed back, 1 candles after the touch. News: Retail Sales m/m 15 min before entry.
4. **Right or wrong:** Right. The data spike swept the low and reversed: 1.5R in 19 minutes.
5. **Best profit reached:** 1.50R (from EA tick log). Worst: 0.14R against.
6. **Better (hindsight):** Nothing.

### #53 · Tue 17 Nov 2026 18:05 · MAIN SELL
1. Entry 3870.08 · SL 3892.04 · TP 3837.01 · **+1.51R** (TP, closed 18 Nov 02:23, held 8.3 h)
2. **Before:** A choppy day 3837–3891, with a fast 35-point jump into the swing high before entry. _(1H: +8 in 4 h, -3 in 24 h; 24 h range 3837–3891; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 3870.94 (candle 17 Nov 13:00, 5 h old, strength 2.4 ATR). Price swept $20.10 past it and a 5M candle closed back, 17 candles after the touch. News: Retail Sales m/m 155 min before entry.
4. **Right or wrong:** Right. It stayed in profit all evening and overnight and reached 1.5R.
5. **Best profit reached:** 1.66R (from EA tick log). Worst: 0.16R against.
6. **Better (hindsight):** Nothing. The wide $22 stop made it slow.
_Missing data: No 5m candles for 65 min during the trade (market closed)._

### #54 · Thu 19 Nov 2026 19:35 · FVG SELL
1. Entry 3690.30 · SL 3703.97 · TP 3662.96 · **+2.00R** (TP, closed 19 Nov 22:01, held 2.4 h)
2. **Before:** A heavy fall from 3876 over two days to 3670, then a small bounce into the gap; 1H trend down. _(1H: -35 in 4 h, -69 in 24 h; 24 h range 3670–3759; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3692.28–3702.97 (candle 19 Nov 18:00, 2 h old). A 5M candle closed back out, 7 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Right and clean: with the trend, 0.05R at most against, 2R in under 2.5 hours. Price fell much further.
5. **Best profit reached:** 2.00R (from EA tick log). Worst: 0.05R against.
6. **Better (hindsight):** Nothing on entry. The biggest runner case: 13.7R followed.

### #55 · Tue 24 Nov 2026 08:45 · MAIN BUY
1. Entry 3623.24 · SL 3612.66 · TP 3639.11 · **-1.00R** (SL, closed 24 Nov 10:26, held 1.7 h)
2. **Before:** A fast night (3620 to 3678 and back) settling near 3625–3640. _(1H: -23 in 4 h, +25 in 24 h; 24 h range 3600–3690; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3619.59 (candle 24 Nov 01:00, 8 h old, strength 2.6 ATR). Price swept $5.93 past it and a 5M candle closed back, 7 candles after the touch.
4. **Right or wrong:** Partly right (+0.83R), then broke lower. Price reached the target later.
5. **Best profit reached:** 0.83R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** A wider stop; this one was half an average candle.

### #56 · Tue 24 Nov 2026 10:35 · MAIN BUY
1. Entry 3614.59 · SL 3606.42 · TP 3629.59 · **+1.84R** (TP, closed 24 Nov 13:01, held 2.4 h)
2. **Before:** The same slide a little lower, into an older swing low, right after trade 55 stopped. _(1H: -12 in 4 h, -0 in 24 h; 24 h range 3600–3690; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3611.19 (candle 23 Nov 15:00, 20 h old, strength 3.0 ATR). Price swept $3.77 past it and a 5M candle closed back, 1 candles after the touch.
4. **Right or wrong:** Right. A quick bounce, then patience: 1.84R in about 2.5 hours.
5. **Best profit reached:** 1.84R (from EA tick log). Worst: 0.29R against.
6. **Better (hindsight):** Nothing.

### #57 · Wed 25 Nov 2026 04:40 · MAIN SELL
1. Entry 3561.56 · SL 3576.33 · TP 3539.40 · **+1.50R** (TP, closed 25 Nov 07:30, held 2.8 h)
2. **Before:** A collapse from 3670 to 3533 in a day, then a bounce to 3569; 1H trend down. _(1H: -6 in 4 h, -123 in 24 h; 24 h range 3533–3678; 1H trend down.)_
3. **Why the EA entered:** 1H swing high at 3568.90 (candle 25 Nov 01:00, 4 h old, strength 1.8 ATR). Price swept $6.43 past it and a 5M candle closed back, 2 candles after the touch.
4. **Right or wrong:** Right. With the trend, almost no drawdown.
5. **Best profit reached:** 1.50R (from EA tick log). Worst: 0.05R against.
6. **Better (hindsight):** Nothing. Price went to 9R.

### #58 · Wed 25 Nov 2026 09:50 · FVG SELL
1. Entry 3528.11 · SL 3543.84 · TP 3496.65 · **+2.00R** (TP, closed 25 Nov 13:58, held 4.1 h)
2. **Before:** The fall resumed to 3512, then a small bounce into the gap; 1H trend down. _(1H: -35 in 4 h, -117 in 24 h; 24 h range 3512–3647; 1H trend down.)_
3. **Why the EA entered:** The zone used is not recorded (no EA log entry with zone details for this trade). The order comment is `ZS_FVG`.
4. **Right or wrong:** Right. It chopped for three hours, up to 0.79R against, then dropped to 2R.
5. **Best profit reached:** 2.00R (from 5m candles). Worst: 0.79R against.
6. **Better (hindsight):** Nothing.

### #59 · Mon 30 Nov 2026 04:00 · FVG BUY
1. Entry 3672.91 · SL 3653.55 · TP 3711.62 · **-1.00R** (SL, closed 30 Nov 07:30, held 3.5 h)
2. **Before:** A strong rally to 3705 overnight, then a pullback into the gap it left; 1H trend up. _(1H: +31 in 4 h, +106 in 24 h; 24 h range 3557–3705; 1H trend up.)_
3. **Why the EA entered:** Retest of a 1H gap 3654.55–3668.51 (candle 30 Nov 02:00, 2 h old). A 5M candle closed back out, 12 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. It reached only 0.26R and drifted through the gap.
5. **Best profit reached:** 0.26R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip a gap made by a one-hour spike.

### #60 · Tue 01 Dec 2026 06:05 · MAIN SELL
1. Entry 3636.07 · SL 3643.95 · TP 3620.74 · **-1.00R** (SL, closed 01 Dec 08:47, held 2.7 h)
2. **Before:** A dip to 3587 and a sharp 50-point rebound into the swing high. _(1H: +21 in 4 h, -25 in 24 h; 24 h range 3587–3678; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 3635.86 (candle 01 Dec 01:00, 5 h old, strength 2.4 ATR). Price swept $7.09 past it and a 5M candle closed back, 1 candles after the touch.
4. **Right or wrong:** Right idea, poor exit: +1.55R at best, just short of the target, then stopped. Price later fell far past target.
5. **Best profit reached:** 1.55R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Taking profit at +1.5R or moving the stop to entry after +1R.

### #61 · Tue 01 Dec 2026 13:50 · MAIN SELL
1. Entry 3661.69 · SL 3671.13 · TP 3646.69 · **-1.00R** (SL, closed 01 Dec 14:31, held 41 min)
2. **Before:** A slow climb all morning from 3628 to 3660, into the previous day's swing high. _(1H: +7 in 4 h, +2 in 24 h; 24 h range 3587–3666; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 3665.82 (candle 30 Nov 13:00, 25 h old, strength 2.9 ATR). Price swept $4.30 past it and a 5M candle closed back, 3 candles after the touch. News: S&P Global Manufacturing PMI 175 min after entry.
4. **Right or wrong:** Partly right (+0.65R), then broke up through the stop. Price later fell to target and far beyond.
5. **Best profit reached:** 0.65R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** A wider stop ($9 against a $19 average candle).

### #62 · Thu 03 Dec 2026 03:15 · FVG SELL
1. Entry 3642.75 · SL 3657.95 · TP 3612.35 · **-1.00R** (SL, closed 03 Dec 03:54, held 39 min)
2. **Before:** A rise to 3670 then a fast $20 fall into the gap zone; 1H trend up. _(1H: -21 in 4 h, +46 in 24 h; 24 h range 3571–3680; 1H trend up.)_
3. **Why the EA entered:** Retest of a 1H gap 3651.78–3656.95 (candle 03 Dec 02:00, 1 h old). A 5M candle closed back out, 3 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. It sold against the 1H trend and price kept climbing 9R.
5. **Best profit reached:** 0.17R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip selling against a clear 1H uptrend.

### #63 · Thu 03 Dec 2026 05:05 · MAIN SELL
1. Entry 3666.39 · SL 3679.96 · TP 3646.20 · **+1.49R** (TP, closed 03 Dec 07:30, held 2.4 h)
2. **Before:** Right after trade 62: a jump to 3679, the top of the recent range. _(1H: +12 in 4 h, +90 in 24 h; 24 h range 3571–3680; 1H trend up.)_
3. **Why the EA entered:** 1H swing high at 3669.72 (candle 02 Dec 22:00, 7 h old, strength 2.0 ATR). Price swept $9.23 past it and a 5M candle closed back, 12 candles after the touch.
4. **Right or wrong:** Right. Choppy for two hours, then 1.5R. Against the 1H trend.
5. **Best profit reached:** 1.52R (from EA tick log). Worst: 0.65R against.
6. **Better (hindsight):** Nothing.

### #64 · Fri 04 Dec 2026 04:30 · FVG BUY
1. Entry 3721.46 · SL 3700.00 · TP 3764.91 · **-1.00R** (SL, closed 04 Dec 04:59, held 29 min)
2. **Before:** A very strong day to 3778, then a steady pullback into the gap, waited in for a long time (162 candles). _(1H: -9 in 4 h, +92 in 24 h; 24 h range 3638–3778; 1H trend up.)_
3. **Why the EA entered:** Retest of a 1H gap 3701.00–3720.41 (candle 03 Dec 13:00, 16 h old). A 5M candle closed back out, 162 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. Stopped in under half an hour as the pullback sped up; price later bounced to target.
5. **Best profit reached:** 0.18R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip a gap price has sat in for hours while still falling.

### #65 · Fri 04 Dec 2026 08:15 · MAIN BUY
1. Entry 3650.56 · SL 3640.70 · TP 3665.56 · **-1.00R** (SL, closed 04 Dec 09:02, held 47 min)
2. **Before:** A hard fall of about 130 points from 3778 to 3644 over the morning. _(1H: -89 in 4 h, -8 in 24 h; 24 h range 3644–3778; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3645.39 (candle 03 Dec 08:00, 24 h old, strength 6.5 ATR). Price swept $3.69 past it and a 5M candle closed back, 6 candles after the touch.
4. **Right or wrong:** Wrong timing: it bought into the fall (second buy of the streak). Price later rose far past target.
5. **Best profit reached:** 0.30R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Wait for the fall to stop.
_Missing data: Only 179 5m candles after the close._

### #66 · Fri 04 Dec 2026 09:05 · MAIN BUY
1. Entry 3637.90 · SL 3631.75 · TP 3652.91 · **-1.00R** (SL, closed 04 Dec 09:45, held 40 min)
2. **Before:** The same fall, three minutes after trade 65 stopped, to 3637. _(1H: -52 in 4 h, -3 in 24 h; 24 h range 3642–3778; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3637.55 (candle 03 Dec 02:00, 31 h old, strength 3.2 ATR). Price swept $4.80 past it and a 5M candle closed back, 0 candles after the touch.
4. **Right or wrong:** Very nearly right: +1.08R in minutes, then one more dip hit the $6 stop. Price later ran 25R.
5. **Best profit reached:** 1.08R (from EA tick log). Worst: 1.02R against.
6. **Better (hindsight):** A wider stop, or moving to entry after +1R.
_Missing data: Only 170 5m candles after the close._

### #67 · Fri 04 Dec 2026 13:30 · FVG SELL
1. Entry 3653.13 · SL 3674.20 · TP 3610.98 · **-1.00R** (SL, closed 04 Dec 15:30, held 2.0 h)
2. **Before:** A base at 3630–3650 after the fall; the sell came in the gap above, with the US jobs report 2 h later. _(1H: -0 in 4 h, -53 in 24 h; 24 h range 3630–3778; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 3653.50–3673.20 (candle 04 Dec 08:00, 6 h old). A 5M candle closed back out, 54 candles after price entered; 4H trend filter said up. News: Unemployment Rate 120 min after entry.
4. **Right or wrong:** Partly right: it reached +1.05R, then the 15:30 data spike took the stop.
5. **Best profit reached:** 1.05R (from EA tick log). Worst: 1.35R against.
6. **Better (hindsight):** Being flat, or stop at entry, before the jobs report.
_Missing data: Only 101 5m candles after the close._

### #68 · Tue 08 Dec 2026 01:40 · MAIN SELL
1. Entry 3780.33 · SL 3796.44 · TP 3756.16 · **-1.00R** (SL, closed 08 Dec 16:36, held 14.9 h)
2. **Before:** A rebound to 3783 and a late push to 3794 into the swing high; 1H trend up. _(1H: +30 in 4 h, -6 in 24 h; 24 h range 3747–3823; 1H trend up.)_
3. **Why the EA entered:** 1H swing high at 3789.03 (candle 07 Dec 16:00, 10 h old, strength 1.9 ATR). Price swept $6.41 past it and a 5M candle closed back, 5 candles after the touch.
4. **Right or wrong:** Partly right. It reached +1.44R, then hovered for 15 hours and stopped. Price then fell to target.
5. **Best profit reached:** 1.44R (from EA tick log). Worst: 1.03R against.
6. **Better (hindsight):** Taking profit near +1.4R; the trade went nowhere for most of its life.

### #69 · Tue 08 Dec 2026 16:40 · MAIN SELL
1. Entry 3787.76 · SL 3802.49 · TP 3765.08 · **+1.54R** (TP, closed 08 Dec 21:52, held 5.2 h)
2. **Before:** A quiet day 3757–3791, then a quick $20 jump back into the swing high, just after trade 68 stopped. _(1H: -9 in 4 h, +9 in 24 h; 24 h range 3747–3795; 1H trend up.)_
3. **Why the EA entered:** 1H swing high at 3797.94 (candle 07 Dec 10:00, 31 h old, strength 2.0 ATR). Price swept $3.55 past it and a 5M candle closed back, 0 candles after the touch.
4. **Right or wrong:** Right. A clean rejection, 1.54R by the evening.
5. **Best profit reached:** 1.54R (from EA tick log). Worst: 0.26R against.
6. **Better (hindsight):** Nothing.

### #70 · Mon 14 Dec 2026 12:45 · MAIN BUY
1. Entry 3685.15 · SL 3674.39 · TP 3701.28 · **+1.50R** (TP, closed 14 Dec 14:26, held 1.7 h)
2. **Before:** A steady slide from 3748 to 3678 over the morning into an older swing low (68 h). _(1H: -18 in 4 h, -22 in 24 h; 24 h range 3683–3748; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3683.32 (candle 11 Dec 17:00, 68 h old, strength 2.1 ATR). Price swept $7.93 past it and a 5M candle closed back, 5 candles after the touch.
4. **Right or wrong:** Right. Some chop, up to 0.57R against, then 1.5R.
5. **Best profit reached:** 1.52R (from EA tick log). Worst: 0.57R against.
6. **Better (hindsight):** Nothing.

### #71 · Tue 15 Dec 2026 04:30 · FVG SELL
1. Entry 3682.33 · SL 3695.01 · TP 3656.54 · **-1.00R** (SL, closed 15 Dec 04:48, held 18 min)
2. **Before:** Down sharply over the past day, then a night bounce to 3685 into the gap. _(1H: +9 in 4 h, -62 in 24 h; 24 h range 3652–3745; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3686.22–3694.01 (candle 14 Dec 17:00, 12 h old). A 5M candle closed back out, 114 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. The bounce kept going; stopped in 18 minutes.
5. **Best profit reached:** 0.06R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Waiting for the bounce to stall before selling.

### #72 · Tue 15 Dec 2026 20:20 · FVG SELL
1. Entry 3721.16 · SL 3733.71 · TP 3696.07 · **+2.00R** (TP, closed 16 Dec 01:20, held 5.0 h)
2. **Before:** A jump from 3690 to 3720 in the hour before, above the top of the 24 h range, after a quiet day. _(1H: +45 in 4 h, +57 in 24 h; 24 h range 3652–3720; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 3722.89–3732.71 (candle 14 Dec 04:00, 40 h old). A 5M candle closed back out, 460 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Right. A spike into the gap that faded, 2R in five hours.
5. **Best profit reached:** 2.00R (from EA tick log). Worst: 0.18R against.
6. **Better (hindsight):** Nothing.
_Missing data: No 5m candles for 65 min during the trade (market closed)._

### #73 · Tue 15 Dec 2026 20:30 · MAIN SELL
1. Entry 3716.09 · SL 3727.82 · TP 3699.05 · **+1.45R** (TP, closed 16 Dec 01:12, held 4.7 h)
2. **Before:** The same spike as trade 72, ten minutes later. _(1H: +45 in 4 h, +57 in 24 h; 24 h range 3652–3720; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 3718.25 (candle 14 Dec 14:00, 30 h old, strength 3.5 ATR). Price swept $8.56 past it and a 5M candle closed back, 6 candles after the touch.
4. **Right or wrong:** Right. Same idea and same win; two sells were open on one move.
5. **Best profit reached:** 1.46R (from EA tick log). Worst: 0.63R against.
6. **Better (hindsight):** Nothing on entry. Two trades on one move doubles the risk.
_Missing data: No 5m candles for 65 min during the trade (market closed)._

### #74 · Wed 16 Dec 2026 19:50 · FVG SELL
1. Entry 3626.34 · SL 3636.03 · TP 3606.97 · **-1.00R** (SL, closed 16 Dec 20:49, held 59 min)
2. **Before:** A further fall to 3613, then a small bounce into the gap; EIA oil data was 140 min before. _(1H: -34 in 4 h, -73 in 24 h; 24 h range 3613–3727; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3629.57–3635.03 (candle 16 Dec 18:00, 2 h old). A 5M candle closed back out, 10 candles after price entered; 4H trend filter said up. News: EIA Crude Oil Stocks Change 140 min before entry.
4. **Right or wrong:** Partly right: +1.16R in 15 minutes, then a sharp reversal took the stop.
5. **Best profit reached:** 1.16R (from EA tick log). Worst: 1.01R against.
6. **Better (hindsight):** Moving the stop to entry after +1R.

### #75 · Wed 16 Dec 2026 22:10 · FVG SELL
1. Entry 3644.97 · SL 3654.42 · TP 3626.09 · **-1.00R** (SL, closed 16 Dec 22:30, held 20 min)
2. **Before:** Just after that reversal: gold had bounced to 3647. _(1H: +29 in 4 h, -71 in 24 h; 24 h range 3613–3723; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3650.17–3653.42 (candle 16 Dec 16:00, 6 h old). A 5M candle closed back out, 62 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. It sold again into a rising bounce and was stopped in 20 minutes; price rose 8R.
5. **Best profit reached:** 0.23R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip a second sell right after the first was run over.

### #76 · Thu 17 Dec 2026 16:20 · MAIN BUY
1. Entry 3671.68 · SL 3660.76 · TP 3688.07 · **+1.50R** (TP, closed 17 Dec 19:02, held 2.7 h)
2. **Before:** A quiet day near 3680, then a drop from 3699 to 3665 into the old swing low. _(1H: -2 in 4 h, +17 in 24 h; 24 h range 3613–3699; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3670.05 (candle 17 Dec 10:00, 6 h old, strength 1.8 ATR). Price swept $8.29 past it and a 5M candle closed back, 3 candles after the touch. News: Philadelphia Fed Manufacturing Index 50 min before entry.
4. **Right or wrong:** Right, but it first went 0.99R against, nearly to the stop, before reaching target.
5. **Best profit reached:** 1.50R (from EA tick log). Worst: 0.99R against.
6. **Better (hindsight):** Nothing.

### #77 · Fri 18 Dec 2026 11:25 · MAIN BUY
1. Entry 3654.75 · SL 3646.72 · TP 3669.67 · **-1.00R** (SL, closed 18 Dec 12:10, held 45 min)
2. **Before:** A slide from 3713 down to 3655, to below the 24 h range. _(1H: -7 in 4 h, -15 in 24 h; 24 h range 3661–3719; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3652.70 (candle 17 Dec 03:00, 32 h old, strength 2.0 ATR). Price swept $4.98 past it and a 5M candle closed back, 3 candles after the touch.
4. **Right or wrong:** Wrong. It bought a falling market and never gained more than 0.10R.
5. **Best profit reached:** 0.10R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip: no sign the fall had stopped.
_Missing data: Only 141 5m candles after the close._

### #78 · Fri 18 Dec 2026 20:15 · MAIN SELL
1. Entry 3659.00 · SL 3664.57 · TP 3644.00 · **-1.00R** (SL, closed 21 Dec 01:09, held 2.2 days)
2. **Before:** A day low of 3628 and a late bounce to 3662. _(1H: +18 in 4 h, -25 in 24 h; 24 h range 3628–3719; 1H trend down.)_
3. **Why the EA entered:** The zone used is not recorded (no EA log entry with zone details for this trade). The order comment is `ZS_MAIN`.
4. **Right or wrong:** Unlucky: on candles it reached +2.14R, short of its target (about 2.7R), then sat over the weekend and was stopped. Price later fell to the target.
5. **Best profit reached:** 2.14R (from 5m candles; the EA log says 0.23R, probably because it did not track the whole trade). Worst: 1.02R against.
6. **Better (hindsight):** Taking profit near +2R or moving the stop to entry; not holding over the weekend.
_Missing data: No 5m candles for 2945 min during the trade (market closed)._

### #79 · Mon 21 Dec 2026 05:25 · MAIN BUY
1. Entry 3647.80 · SL 3642.69 · TP 3662.80 · **+2.94R** (TP, closed 21 Dec 06:40, held 75 min)
2. **Before:** A night rally to 3690, then a full give-back to 3644 into an old swing low. _(1H: -6 in 4 h, -54 in 24 h; 24 h range 3628–3710; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing low at 3646.87 (candle 18 Dec 22:00, 55 h old, strength 3.3 ATR). Price swept $3.18 past it and a 5M candle closed back, 8 candles after the touch.
4. **Right or wrong:** Right and the best trade: 2.94R in 75 minutes with a $5 stop.
5. **Best profit reached:** 2.94R (from EA tick log). Worst: 0.27R against.
6. **Better (hindsight):** Nothing.

### #80 · Mon 21 Dec 2026 06:05 · FVG SELL
1. Entry 3655.97 · SL 3669.08 · TP 3629.76 · **-1.00R** (SL, closed 21 Dec 06:48, held 43 min)
2. **Before:** Right after trade 79's dip: gold was recovering from 3644 into the gap above. _(1H: -16 in 4 h, -22 in 24 h; 24 h range 3628–3690; 1H trend no clear trend.)_
3. **Why the EA entered:** Retest of a 1H gap 3658.27–3668.08 (candle 21 Dec 05:00, 1 h old). A 5M candle closed back out, 1 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Wrong. It sold into the bounce that trade 79 was buying.
5. **Best profit reached:** 0.28R (from EA tick log). Worst: 1.00R against.
6. **Better (hindsight):** Skip a sell while an opposite trade is working.

### #81 · Mon 21 Dec 2026 10:50 · MAIN BUY
1. Entry 3643.97 · SL 3639.20 · TP 3658.91 · **-1.00R** (SL, closed 21 Dec 14:02, held 3.2 h)
2. **Before:** A drift lower through the morning after failing at 3670. _(1H: -7 in 4 h, -21 in 24 h; 24 h range 3628–3690; 1H trend no clear trend.)_
3. **Why the EA entered:** The zone used is not recorded (no EA log entry with zone details for this trade). The order comment is `ZS_MAIN`.
4. **Right or wrong:** Partly right: +1.65R at best, short of target, then broke down hard.
5. **Best profit reached:** 1.65R (from 5m candles). Worst: 1.00R against.
6. **Better (hindsight):** Taking profit at +1.5R or moving the stop to entry after +1R.

### #82 · Tue 22 Dec 2026 08:10 · FVG SELL
1. Entry 3606.27 · SL 3609.69 · TP 3599.91 · **+1.86R** (TP, closed 22 Dec 08:21, held 11 min)
2. **Before:** Down 60 points on the day, a small bounce to 3609 into the gap; 1H trend down. _(1H: -5 in 4 h, -60 in 24 h; 24 h range 3594–3670; 1H trend down.)_
3. **Why the EA entered:** Retest of a 1H gap 3608.49–3608.66 (candle 22 Dec 07:00, 1 h old). A 5M candle closed back out, 2 candles after price entered; 4H trend filter said up.
4. **Right or wrong:** Right. With the trend, 1.86R in 11 minutes on a $3.40 stop.
5. **Best profit reached:** 1.89R (from EA tick log). Worst: 0.13R against.
6. **Better (hindsight):** Nothing.

### #83 · Tue 22 Dec 2026 17:55 · MAIN SELL
1. Entry 3602.40 · SL 3622.85 · TP 3571.72 · **+1.50R** (TP, closed 23 Dec 17:18, held 23.4 h)
2. **Before:** After a low at 3568, one strong hour back up to 3622 into the swing high; consumer confidence data 55 min before. _(1H: +18 in 4 h, -21 in 24 h; 24 h range 3568–3636; 1H trend down.)_
3. **Why the EA entered:** 1H swing high at 3604.54 (candle 22 Dec 11:00, 7 h old, strength 2.8 ATR). Price swept $17.31 past it and a 5M candle closed back, 14 candles after the touch. News: CB Consumer Confidence Index 55 min before entry.
4. **Right or wrong:** Right with the 1H trend, but slow: almost a full day, mostly flat.
5. **Best profit reached:** 1.60R (from EA tick log). Worst: 0.56R against.
6. **Better (hindsight):** Nothing needed.
_Missing data: No 5m candles for 65 min during the trade (market closed). Only 195 5m candles after the close._

### #84 · Thu 24 Dec 2026 05:10 · MAIN SELL
1. Entry 3628.61 · SL 3636.20 · TP 3613.61 · **-1.00R** (SL, closed 24 Dec 05:58, held 48 min)
2. **Before:** A rally from 3575 to 3635 overnight into an older swing high (52 h); short holiday session. _(1H: +10 in 4 h, +36 in 24 h; 24 h range 3568–3635; 1H trend no clear trend.)_
3. **Why the EA entered:** 1H swing high at 3629.97 (candle 22 Dec 01:00, 52 h old, strength 2.6 ATR). Price swept $5.24 past it and a 5M candle closed back, 4 candles after the touch.
4. **Right or wrong:** Wrong. Reached +0.38R, then stopped in under an hour. Only 24 h or less of data exists after it.
5. **Best profit reached:** 0.38R (from EA tick log). Worst: 1.04R against.
6. **Better (hindsight):** Skip very old levels and thin holiday mornings.
_Missing data: Only 55 5m candles after the close._
