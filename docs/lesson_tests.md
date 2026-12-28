# Small lessons from the journal, tested one at a time (28 Dec)

Settings were fixed before the first run. EA v1.3 is unchanged.
Demo = 76 trades up to 21 Dec (the journal's own data). Jan-Sep = older data the journal never saw. Both are replays on 5m candles.

| Change | Demo | Biggest drop | Jan-Sep | Biggest drop | Verdict |
|---|---|---|---|---|---|
| EA as it is | +15.5R | 8.5 | +42.9R | 16.0 | |
| Half off at TP, rest runs to 3R | +25.3R | 8.3 | +36.1R | 14.4 | Failed on the older data |
| Half off at TP, rest runs to 4R | +16.6R | 8.3 | +20.6R | 20.4 | Failed |
| Skip entries after a steady slide | +0.5R | 7.0 | +35.2R | 11.0 | Failed, skips too many winners |
| Never open against its own open trade | +15.0R | 8.5 | +44.0R | 14.0 | About the same money, slightly smaller drop on old data |
| Skip trades with SL over $15 | +17.0R | 4.5 | +33.0R | 15.0 | Failed on the older data |
| Close before the weekend | +15.4R | 8.5 | +42.8R | 15.1 | No real difference |

"Trader's call" in the journal is hindsight: the result was known when it was written. It is not evidence of an edge.
