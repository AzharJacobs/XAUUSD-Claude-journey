# Fast or slow arrival at the level (28 Dec)

Rule: distance price ran into the sweep's furthest point in the last 30 minutes, divided by the average 1H range of the 24 hours before. 0.93 or more = FAST. MAIN trades only.
The cut-off is the middle value of the 60 blind trades. It was committed (c232bd0) before the unseen trades were run.

| | Fast | Slow |
|---|---|---|
| The 60 blind trades (already seen) | 22 trades, 41% won, +2.8R | 21 trades, 43% won, +6.6R |
| **Unseen Jan-Sep** | **83 trades, 48% won, +20.8R** | **71 trades, 38% won, +3.7R** |
| Unseen Jan-May | 43, 51%, +14.1R | 35, 37%, +0.3R |
| Unseen Jun-Sep | 40, 45%, +6.7R | 36, 39%, +3.4R |
| Demo (already studied) | 30, 50%, +8.3R | 22, 41%, +4.3R |

Skipping slow MAIN trades: Jan-Sep +30.8R, biggest drop 9.0 (EA +42.9R, drop 16.0). Demo +11.3R, drop 8.0 (EA +15.5R, drop 8.5).
Against 1000 random skips of the same size on Jan-Sep: 33% made as much money or more, 3% had a drop as small.

Reading: fast was better on the unseen trades and on demo, but not on the 60 the idea came from. A 10 point gap in win rate on 154 trades can still be luck. Slow trades still made money, so skipping them costs money.
Decision: EA unchanged. Every new demo MAIN trade gets a fast/slow label.
