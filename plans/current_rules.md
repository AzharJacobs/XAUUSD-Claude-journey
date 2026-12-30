# Current gold rules (v3, 30 Dec 2026, before the first trade)

Paper only. ZoneSweepEA stays unchanged. **Fixed until 20 closed trades**, then reviewed. Read this and the Lessons tab before every plan.

## Setup 1 (main): sweep and snap back
Same rules as ZoneSweep MAIN (`docs/ea_rules.md`), including its skip rules.
1. Price goes $3 or more past an untouched 1H swing high or low.
2. A 5M candle closes back over the level within 6 hours. Enter at the next candle.
3. SL $1 past the furthest point, skip if over $25. Target: $15 or 1.5R, whichever is bigger.
- **No 1H trend rule here.** Most of its money came from trades against the 1H trend (80% on Sep-Dec, 63% on Jan-Sep).
- **What I add:** my read, written before the entry where I can: who is in control, fast or slow arrival, how sure I am. The trade counts either way. This tests if my reading can tell its good trades from its bad ones.

## Setup 2: break after a failed retest, only with the 1H trend
A = the average 1H candle of the last 24 hours.
1. New 12-hour high or low, then a 5M close 0.75A or more away from it.
2. Price gives back half or more of that bounce but does not break the high or low.
3. A 5M candle closes past the first bounce. Enter at the next candle.
4. SL $1 past the retest, $3 to $25 wide. Target 2R.
5. **1H trend rule:** buy only if the last closed 1H candle is above the 1H 50 EMA, sell only if below.
6. Dead if the high or low breaks, or 24 hours after the first bounce.

## Both
- No new trades on 31 Dec (thin market). Gold is closed on 1 Jan.
- No half off and no moving the SL.
- US news within 2 hours: mark it, still take the trade. Compare later.
- 5M chart, spread paid. SL and target in the same candle = Lost.
- Results are kept apart for each setup. A setup I only saw afterwards goes in **Missed**.

## Grades: can I tell the good trades from the bad?
Every setup gets a grade **before entry**, with one line saying why. A = take it, B = unsure, C = would skip.
- All grades are traded on paper, so C trades can be scored too.
- If a setup could come between check-ins, I grade the level ahead ("if this low is swept: C, because...").
- No grade before entry = left out of the grade test. A grade is never changed afterwards.
- B is for real doubt, not a hiding place. If more than half are B, say so in Reviews.
- **First look at 20 graded trades:** A must beat C by 0.5R or more per trade. **Decision at 50:** the gap must still be there. Only then does it go into the pipeline.

## What the old data says (R per trade)
| | Sep-Dec | Jan-Sep |
|---|---|---|
| Setup 1 | 52 trades, +12.6R | 197 trades, +33.9R |
| Setup 1, only with the 1H trend | 12, +0.7R | 62, +10.4R |
| Setup 2, no trend rule | 74, +7.0R | 179, +10.0R |
| Setup 2, only with the 1H trend | 16, +2.0R | 32, +10.0R |
