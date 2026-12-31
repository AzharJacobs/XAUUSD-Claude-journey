"""Idea from 30 and 31 Dec: both lows of the night came at 03:00-03:05 SAST. Is a ZoneSweep MAIN entry between 03:00 and 04:00 SAST better? One look, window fixed before the run."""
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()): import lesson_tests as L
v = [((q[0]["t"] + L.Z), q[0]["d"], q[2]) for q in L.play() if q[0]["su"] == "MAIN"]
for n, g in (("03:00-04:00", lambda t, d: t.hour == 3), ("03:00-04:00 buys", lambda t, d: t.hour == 3 and d > 0), ("other hours", lambda t, d: t.hour != 3)):
    r = [x for t, d, x in v if g(t, d)]; print(f"{n:18s}{len(r):4d} trades {100 * sum(x > 0 for x in r) / max(1, len(r)):3.0f}% {sum(r):+.1f}R {sum(r) / max(1, len(r)):+.2f} each")
