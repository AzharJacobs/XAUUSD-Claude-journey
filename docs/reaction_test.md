# Does the first 30 minutes show whether a trade works? (28 Dec)

Fast = price moved half the risk in our favour within 30 minutes of entry.

| | Demo | Jan-Sep |
|---|---|---|
| Fast trades won | 62% of 39 | 57% of 149 |
| Slow trades won | 24% of 37 | 23% of 129 |
| Closing every slow trade after 30 min | +18.1R (EA +15.5R) | +31.6R (EA +42.9R) |

The sign holds on data the journal never saw. Part of it is natural, since a fast trade is already closer to TP.
Closing all slow trades does not work: slow trades are usually already down by then, and the winners among them are lost.

The market types in `scripts/market_read.py` were named after seeing the results, so their win rates prove nothing.
