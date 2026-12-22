# What the day journal taught me

> **Update:** findings 2 and 4 and some of the corrections at the end did not hold on older candles. See `docs/older_candles_results.md`.

From reading all 60 days in `journal/days.md` and rebuilding every EA signal from the candles. The rebuild matches all 77 real trades.

## 1. MAIN is a back-and-forth setup

It bets that a push past a level fails. That works when gold is turning at both ends, and not when gold is going one way.

| Kind of day (my read afterwards) | MAIN trades | Wins | Total R |
|---|---|---|---|
| Back and forth | 25 | 16 | +18.3 |
| Trend up | 6 | 4 | +4.8 |
| Reversal | 8 | 2 | -3.0 |
| Trend down | 13 | 2 | -7.7 |

- **Good example:** 8 Oct. Price turned at both ends all day, and MAIN won 4 of 5.
- **Bad examples:** 7 Oct, 19 Oct, 10 Nov and 4 Dec. MAIN kept buying a fall that did not stop.
- These labels were made after the day, so they cannot be used as a rule. Finding 2 can.

## 2. The clue you can see at entry: has the day still got room?

Compare today's range so far with the usual daily range (average of the last 10 days).

| MAIN signals in NY, one trade at a time | Trades | Wins | Total R |
|---|---|---|---|
| Day has used **under 60%** | 18 | 15 | **+22.6** |
| Day has used 60% or more | 56 | 21 | +0.4 |

- I found this on the EA's real trades, then checked it on signals the EA never traded: 9 wins from 11 (+11.9R).
- It was positive in all 3 months, and also with cut-offs from 50% to 80%.
- **Why it makes sense:** on a quiet day a sweep usually fails. On a day that has already moved a lot, something is pushing price, and the push often goes on.
- **Be careful:** those 18 trades came from only 11 days, and I tried about 7 ideas before this one stood out.
- It does not fix London: 4 wins from 16 (-4.1R).

## 3. FVG is weak

- Signals the EA skipped: 8 wins from 35 (-11.0R).
- Worst when the day has already run in the trade's direction: 1 win from 12, traded and skipped together.
- **Examples:** 12 Nov and 16 Dec, sold late after a long fall.

## 4. The EA's "major swing" filter may be hurting

- It skipped 73 MAIN signals (SL within $25) that would have made +23.2R in total. Many overlap, so the real number would be lower.

## 5. The EA missed signals without a clear reason

- 27 signals passed all the rules but no trade was opened, such as 3-5 Nov, 25-27 Nov and 9-10 Dec.
- Most likely MT5 was closed or offline. The EA's `heartbeat` and `events` log files would show it.

## Corrections to rules v1

Checked on the MAIN signals the EA never traded:

| Rule v1 | Holds up? |
|---|---|
| Skip zones over 3 days old | Yes: 1 win from 7 (-4.3R) |
| MAIN only in NY | Yes: NY +25.8R, Asia +8.7R, London -6.4R |
| Skip if price sits past the zone over 2 hours | **No:** 7 wins from 17 (+1.2R) |
| TP 1.5x further | **No:** +25.6R against +28.1R with the normal TP |
