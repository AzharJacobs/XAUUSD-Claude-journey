# Why the EA missed signals

From the EA's own logs (29 Sep to 22 Dec). Times are SAST. Rerun with `python3 scripts/uptime_check.py`.

## The EA was off 28% of the time

Up to 18 Dec it was on for 961 of 1331 market hours. The main gaps:

| Off from | Until | Market hours |
|---|---|---|
| Mon 12 Oct 20:00 | Wed 14 Oct 21:00 | 47 |
| Fri 23 Oct 14:00 | Mon 26 Oct 08:00 | 17 |
| Fri 30 Oct 21:00 | Fri 6 Nov 07:00 | 100 |
| Wed 11 Nov 03:00 | Thu 12 Nov 07:00 | 27 |
| Wed 18 Nov 09:00 | Thu 19 Nov 09:00 | 23 |
| Wed 25 Nov 12:00 | Fri 27 Nov 22:00 | 54 |
| Fri 4 Dec 23:00 | Tue 8 Dec 00:00 | 24 |
| Tue 8 Dec 22:00 | Thu 10 Dec 21:00 | 45 |
| Fri 11 Dec 02:00 | Mon 14 Dec 07:00 | 28 |

The gaps are long blocks, so MT5 was closed or the PC was off or asleep. The logs cannot say which.

## The 27 signals

| Reason | Signals |
|---|---|
| EA was off | 24 |
| 28 Sep, before v1.3 was running | 2 |
| Lot too small at $10 risk (15 Oct) | 1 |

The 24 would have made about -3.2R, so the gaps cost nothing this time. That was luck. A forward test with big gaps does not show what the EA really does.

The 3 signals on the evening of 4 Dec were skipped by the weekly loss limit, as designed.

## Trades that close while the EA is off

- SL and TP still work, because they sit with the broker.
- But the EA does not log the trade, and its loss-streak and drawdown stops never see it. This happened on 30 Oct, 25 Nov and 21 Dec.

## Two copies were running

- From 26 to 30 Oct two copies ran together, one at $25 risk and one at $10. Both also started on 12 Oct and 6 Nov.
- That is why the trade on 28 Oct opened twice.
- Both copies share the same loss-streak and drawdown counters, so losses were counted twice in that time. Run **one** copy only.
- Since 6 Nov only one copy shows in the logs.

## Is my rebuild right?

Yes. All 232 signals I rebuilt while the EA was on are in the EA's own log, and the log has none that I missed.
