"""Only trade with the 1H trend? Fixed before the first run.
Main definition: last closed 1H candle above its 50 EMA = up, below = down. Second look: last two 1H swing highs and lows both rising = up, both falling = down, else mixed.
Tested on ZoneSweep MAIN (sweep and snap back), FVG, and rules v2 (break after a failed retest)."""
import sys; sys.path.insert(0, "scripts")
import bisect, contextlib, io
from datetime import timedelta as TD
with contextlib.redirect_stdout(io.StringIO()): import lesson_tests as L; import turn_build as B
import ea_replay as er
H, ht = er.h1, er.ht; E = []
for x in H: E.append(x[4] if not E else E[-1] + 2 / 51 * (x[4] - E[-1]))
SW = [(ht[i] + TD(hours=3), v, s) for i in range(2, len(H) - 2) for v, s in ((H[i][2], 1), (H[i][3], -1)) if all((H[i][2] > H[i + k][2]) if s > 0 else (H[i][3] < H[i + k][3]) for k in (-2, -1, 1, 2))]
def ema(t):
    i = bisect.bisect_right(ht, t - TD(hours=1)) - 1; return 0 if i < 50 else 1 if H[i][4] > E[i] else -1
def struct(t):
    a = [v for q, v, s in SW if s > 0 and q <= t][-2:]; b = [v for q, v, s in SW if s < 0 and q <= t][-2:]
    return 0 if len(a) < 2 or len(b) < 2 else 1 if a[1] > a[0] and b[1] > b[0] else -1 if a[1] < a[0] and b[1] < b[0] else 0
def line(n, g):
    g = sorted(g); c = p = dd = 0
    for _, r in g: c += r; p = max(p, c); dd = max(dd, p - c)
    print(f"  {n:34s}{len(g):4d} trades {100 * sum(r > 0 for _, r in g) / max(1, len(g)):3.0f}% {c:+6.1f}R  {c / max(1, len(g)):+.2f} each  drop {dd:.1f}")
o = L.play(); sets = {"ZoneSweep MAIN": [(q[0]["t"], q[0]["d"], q[2]) for q in o if q[0]["su"] == "MAIN"], "ZoneSweep FVG": [(q[0]["t"], q[0]["d"], q[2]) for q in o if q[0]["su"] == "FVG"],
     "Rules v2 (break)": [(B.M[c["p"]["e2"][0]][0], -c["s"], c["r2"]) for c in B.C if c["r2"] is not None]}
for n, v in sets.items():
    print(n); line("all", [(t, r) for t, d, r in v])
    for nm, g in (("1H EMA50", ema), ("1H swings", struct)):
        line(f"with the {nm} trend", [(t, r) for t, d, r in v if g(t) == d]); line(f"against the {nm} trend", [(t, r) for t, d, r in v if g(t) == -d])
