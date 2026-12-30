# Only trade with the 1H trend? (30 Dec)

Trend = last closed 1H candle above or below its 50 EMA. Rules were fixed before the run (`scripts/trend1h_test.py`).

| | Sep-Dec with | Sep-Dec against | Jan-Sep with | Jan-Sep against |
|---|---|---|---|---|
| ZoneSweep MAIN | 12, +0.7R | 39, +10.1R | 62, +10.4R | 134, +21.5R |
| ZoneSweep FVG | 21, 0.0R | 3, +3.0R | 67, -1.0R | 12, +6.0R |
| Break after a failed retest | 16, +2.0R | 56, +7.0R | 32, +10.0R | 145, +2.0R |

- **Sweep and snap back:** the rule would remove most of the profit. A sweep of a low is usually a buy after a fall, so it is against the 1H trend by nature.
- **Break setup:** with the trend was as good per trade on Sep-Dec (+0.12 each) and better on Jan-Sep (+0.31 against +0.01), with a smaller biggest drop (4R in both). Few trades, so not proof.
- A second trend measure (1H swing highs and lows) disagreed on Jan-Sep in both setups, so the result depends on how trend is measured.
