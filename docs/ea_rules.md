# ZoneSweepEA v1.3: the rules in plain words

Source: `ea/ZoneSweepEA_v1_3.mq5`. Numbers are the defaults in the code. All times are SAST.

The EA checks for a trade once, each time a 5M candle closes. It runs two setups. Each setup can have one trade open at a time.

## Setup 1: MAIN (sweep and close back)

**Find the zone (1H)**
- Swing low = a 1H low that the 2 candles on each side do not go below. This is a buy zone.
- Swing high = the same thing upside down. This is a sell zone.
- A zone starts working 3 hours after its candle opened, and lasts 120 hours (5 days).

**Check the zone (when price first touches it)**
- Price must have moved away by at least 1.5x the average 1H candle, within 6 hours of the swing.
- Skip it if it is the biggest high or low of the 10 hours on each side ("major swing").

**Enter**
1. Price touches the zone.
2. Price goes at least $3.00 past it.
3. A 5M candle closes back on the right side: above the level for a buy, below it for a sell. Enter at market.
- Steps 2 and 3 must happen within about 6 hours of the touch (72 candles of 5M).
- Each zone gives one signal only.

**Exit**
- SL: $1.00 past the furthest point of the sweep.
- TP: $15.00 from entry, or 1.5x the SL distance if that is bigger.

There is **no trend filter** on this setup.

## Setup 2: FVG (retest of a 1H gap)

**Find the gap (1H)**
- Three candles in a row where candle 1 and candle 3 do not overlap. The space between them is the gap.
- The body of the middle candle must be bigger than 1x the average 1H candle.
- The gap can be used once candle 3 closes, and lasts 48 hours after that.

**Enter**
1. Price comes back into the gap.
2. A 5M candle closes back out on the side the gap points to. That candle must still have been in the gap, or within $0.50 of it. Enter at market.
- The gap is dead if a 5M candle closes more than $3.00 through the far side.
- Trend filter: buy only if the last closed 4H candle is above the 4H EMA50. Sell only if it is below.
- Each gap gives one signal only.

**Exit**
- SL: $1.00 past the far side of the gap, or past the entry candle's wick if that is further.
- TP: 2x the SL distance.
- Skip if the SL is under $3.00.

## Both setups

- Skip if the SL is wider than $25.00, or the spread is above $0.60.
- Lot size is set from the risk in USD and rounded down. Skip if that is below the smallest lot.
- After entry nothing is moved: no break-even, no trailing, no early close. Trades run to SL or TP, also over a weekend.
- There is no session filter and no news filter.

**Pauses (new trades only; open trades keep running)**
- Weekly: down 5x the risk amount. Starts again Monday 02:00.
- Safety: 15 losses in a row, or $200 below the EA's best point. Stays paused until reset by hand.

## What the trades show about the live settings

- **Risk was about $25, not the $10 in the code.** The lot sizes fit $25 on 75 of 77 trades.
- **Two trades fit $10 instead:** 15 Oct 05:10 and the smaller of the two on 28 Oct 17:15.
- **28 Oct 17:15 opened twice**, 1 millisecond apart (0.03 and 0.01 lots). One EA should not do that. Most likely a second copy was running on another chart with the default $10. The files cannot prove it.
- The first trade (29 Sep) has the comment `ZoneSweep`, not `ZS_MAIN`, so it probably came from an older version.
- SL and TP were never moved on any closed trade.

## Things in the code to know about

- **FVG stop can sit inside an earlier wick.** It uses the entry candle's wick, not the deepest wick since price entered the gap.
- **Signals missed while the EA is off are not traded later.** On restart it marks those zones and gaps as used.
