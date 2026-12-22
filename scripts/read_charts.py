"""One row per trade for reading by eye: 1H picture before the entry (left) and the 5m trade (right). Usage: read_charts.py out.png 1 2 3 ..."""
import sys, bisect
from datetime import timedelta as TD
sys.argv, args = [sys.argv[0], "x"], sys.argv[1:]
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import features as f, ea_replay as er, management_check as m
S, T = er.matched(); G = [t for t in T if t["n_"] in list(map(int, args[1:]))]; Z = f.b.SAST
def candles(ax, b, fmt):
    for i, x in enumerate(b):
        c = "#26a69a" if x[4] >= x[1] else "#ef5350"; ax.plot([i, i], [x[3], x[2]], color=c, lw=.8); ax.add_patch(plt.Rectangle((i - .35, min(x[1], x[4])), .7, max(abs(x[4] - x[1]), .05), color=c))
    k = max(1, len(b) // 8); r = range(0, len(b), k); ax.set_xticks(r); ax.set_xticklabels([(b[i][0] + Z).strftime(fmt) for i in r], fontsize=7); ax.tick_params(axis="y", labelsize=7); ax.grid(alpha=.2); ax.yaxis.tick_right()
def hourly(a, z):
    o = {}
    for x in f.m5[bisect.bisect_left(f.mt, a):bisect.bisect_right(f.mt, z)]:
        h = x[0].replace(minute=0)
        if h in o: q = o[h]; q[2] = max(q[2], x[2]); q[3] = min(q[3], x[3]); q[4] = x[4]
        else: o[h] = [h, *x[1:5]]
    return list(o.values())
fig, A = plt.subplots(len(G), 2, figsize=(20, 4.3 * len(G)), gridspec_kw=dict(width_ratios=[1, 1.5]), squeeze=False)
for (L, R), t in zip(A, G):
    s = t["sig"]; d = s["d"]; e, sl, tp = t["e"], t["sl"], t["tp"]; res, end = m.run(s["t"], d, e, sl, tp)[:2]
    H = hourly(s["t"] - TD(days=5 if s["t"].weekday() < 3 else 3), s["t"] + TD(hours=10)); candles(L, H, "%d %b\n%H:%M"); k = bisect.bisect_right([h[0] for h in H], s["t"]) - 1
    L.axvline(k, color="k", lw=.7, ls=":"); L.plot(k, e, "k^" if d > 0 else "kv", ms=9)
    i = bisect.bisect_left(f.mt, s["t"]); j = bisect.bisect_left(f.mt, end); lo = max(0, i - 48); B = f.m5[lo:min(j + 30, i + 230)]; candles(R, B, "%H:%M"); a, q = i - lo, min(j, i + 229) - lo
    R.add_patch(plt.Rectangle((a, min(e, sl)), max(q - a, 1), abs(e - sl), color="#ef5350", alpha=.18)); R.add_patch(plt.Rectangle((a, min(e, tp)), max(q - a, 1), abs(e - tp), color="#26a69a", alpha=.15))
    lv = [s["level"]] if t["setup"] == "MAIN" else [s["top"], s["bot"]]
    for ax in (L, R):
        for y in lv: ax.axhline(y, color="#1565c0", ls="--", lw=1)
    R.set_title(f"#{t['n_']} {t['setup']} {'BUY' if d > 0 else 'SELL'} {(s['t'] + Z):%a %d %b %H:%M} e {e:.1f} sl {sl:.1f} tp {tp:.1f} -> {'WIN' if res > 0 else 'LOSS'} {(end + Z):%d %b %H:%M}", loc="left", fontsize=11, weight="bold")
plt.tight_layout(); plt.savefig(args[0], dpi=58)
