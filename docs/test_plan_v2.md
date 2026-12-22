# Test plan v2: quiet day NY sweep

> **Status: FAILED on older candles and dropped.** See `docs/older_candles_results.md`.

One setup, built from the day journal. It replaces rules v1. Demo or paper only.

## The rules

1. **Time:** NY session only (14:00 SAST in US summer time, 15:00 in winter time, until the NY close).
2. **Quiet day:** today's range so far is under 60% of the average daily range of the last 10 days.
3. **Setup:** the EA's normal MAIN setup. Price goes $3 or more past a 1H swing, then a 5M candle closes back.
4. **Zone age:** skip zones older than 3 days.
5. **SL and TP:** same as the EA. SL $1 past the wick, skip if over $25. TP $15 or 1.5x the SL, whichever is bigger.
6. **One trade at a time.**
7. The EA's "major swing" and "weak zone" filters are **off**, but each trade is marked so we can compare.

FVG is written down but not counted.

## How it did on the data it was built from

18 trades in about 12 weeks, 15 wins, +22.6R. **This is not proof**, because the idea came from this data. No zone older than 3 days was in that group.

## The tests

1. **Older candles first.** Run the locked rules on gold candles from before 28 Sep 2026, which I have never seen.
2. **Then forward, day by day,** with a journal entry for each day.

**Pass:** at least 20 trades, 50% or more wins, and an average of +0.2R or better.
**Fail:** anything less. Then the idea is dropped, not adjusted until it fits.
