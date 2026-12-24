# Do my own rules work on old data? No (24 Dec)

Script: `scripts/my_rules_test.py`. Levels are 1H swings from the last 5 days. Settings fixed before the first run. One trade at a time, half off at TP1, SL to entry. "Day" = entries 08:45-21:30, closed at 22:00.

| Rules | Sep-Dec | Jan-Sep |
|---|---|---|
| Mine now (setup 1 + 2), day | 105 trades, 41%, +9.6R | 297 trades, 37%, **-11.5R**, streak 18 |
| Mine now, day and night | 139 trades, 37%, -6.3R | 416 trades, 32%, **-41.1R** |
| Setup 1 only (snap back), day | +8.0R | -2.7R |
| Setup 1 only, day and night | +16.9R | +10.4R, drop 19.7R |
| Setup 2 only (failed second push), day | +2.4R | -6.5R |
| NEW setup 3 (join the move), day | 30 trades, +4.7R | 65 trades, -3.3R |
| All three, day | +14.0R | -10.7R |

- **My rules v1 do not hold up.** They make a little on Sep-Dec and lose on Jan-Sep.
- **Joining the move, done this simply, does not fix it.**
- Setup 1 is close to the EA's own MAIN idea. It is the only part positive in both periods (day and night), and it is weak: +0.04R a trade on Jan-Sep.
- For comparison, the EA made +42.9R on Jan-Sep and +15.5R on its demo trades. It was built on the Jan-Sep data, so that number is flattering.
- Limits: a real plan picks levels by judgement and avoids news. This checks the rules, not my judgement.

## Decision
- Stop trading rules v1 after today's plan (24 Dec) is scored. No point collecting 18 more trades on rules that fail on old data.
- Next: judge the EA's own signals (take or skip, with a reason, before the result), because the EA is the part with some edge.
