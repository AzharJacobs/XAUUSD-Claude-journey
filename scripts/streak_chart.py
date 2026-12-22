"""Draws a losing streak like a trader sees it: 1H context, then 5m with each entry, SL, TP and the level it traded from. Usage: streak_chart.py out.png 64 65 66 67 68"""
import sys, bisect
from datetime import timedelta as TD
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import features as f, ea_replay as er, management_check as m
S, T = er.matched(); ids = list(map(int, sys.argv[2:])); G = [t for t in T if t["n_"] in ids]
def candles(ax, b, w):
    for i, x in enumerate(b):
        c = "#26a69a" if x[4] >= x[1] else "#ef5350"
        ax.plot([i, i], [x[3], x[2]], color=c, lw=.8); ax.add_patch(plt.Rectangle((i - w / 2, min(x[1], x[4])), w, max(abs(x[4] - x[1]), .05), color=c))
    k = max(1, len(b) // 9); ax.set_xticks(range(0, len(b), k)); ax.set_xticklabels([(b[i][0] + f.b.SAST).strftime("%d %b\n%H:%M") for i in range(0, len(b), k)], fontsize=8); ax.grid(alpha=.2); ax.yaxis.tick_right()
def hourly(a, z):
    o = {}
    for x in f.m5:
        if a <= x[0] <= z:
            h = x[0].replace(minute=0)
            if h in o: q = o[h]; q[2] = max(q[2], x[2]); q[3] = min(q[3], x[3]); q[4] = x[4]
            else: o[h] = [h, *x[1:5]]
    return list(o.values())
n = len(G); fig, A = plt.subplots(n + 1, 1, figsize=(14, 5.2 * (n + 1)))
a, z = G[0]["sig"]["t"], G[-1]["sig"]["t"]; H = hourly(a - TD(days=4), z + TD(hours=30)); candles(A[0], H, .7); hs = [x[0] for x in H]
for t in G:
    s = t["sig"]; i = bisect.bisect_right(hs, s["t"]) - 1; up = s["d"] > 0
    A[0].annotate(f"#{t['n_']} {'BUY' if up else 'SELL'}", (i, t["e"]), xytext=(0, -45 if up else 45), textcoords="offset points", ha="center", fontsize=9, weight="bold", arrowprops=dict(arrowstyle="->", lw=1.5))
A[0].set_title("1H: the bigger picture (SAST)", loc="left")
for ax, t in zip(A[1:], G):
    s = t["sig"]; d = s["d"]; end = m.run(s["t"], d, t["e"], t["sl"], t["tp"])[1]
    i = bisect.bisect_left(f.mt, s["t"]); j = bisect.bisect_left(f.mt, end); lo = max(0, i - 60); B = f.m5[lo:j + 50]; candles(ax, B, .7); e = i - lo; q = j - lo
    ax.add_patch(plt.Rectangle((e, min(t["e"], t["sl"])), max(q - e, 1), abs(t["e"] - t["sl"]), color="#ef5350", alpha=.18)); ax.add_patch(plt.Rectangle((e, min(t["e"], t["tp"])), max(q - e, 1), abs(t["e"] - t["tp"]), color="#26a69a", alpha=.15))
    for y in ([s["level"]] if t["setup"] == "MAIN" else [s["top"], s["bot"]]): ax.axhline(y, color="#1565c0", ls="--", lw=1)
    ax.annotate("ENTRY", (e, t["e"]), xytext=(-45, 30 * -d), textcoords="offset points", weight="bold", arrowprops=dict(arrowstyle="->")); ax.annotate("SL HIT", (q, t["sl"]), xytext=(25, -20 * d), textcoords="offset points", weight="bold", arrowprops=dict(arrowstyle="->"))
    ax.set_title(f"#{t['n_']} {t['setup']} {'BUY' if d > 0 else 'SELL'} {(s['t'] + f.b.SAST):%d %b %H:%M} at {t['e']:.1f}, SL {t['sl']:.1f}, TP {t['tp']:.1f} (blue = the EA's 1H level, drawn {(s['zt'] + f.b.SAST):%d %b %H:%M})", loc="left", fontsize=10)
plt.tight_layout(); plt.savefig(sys.argv[1], dpi=75)
