"""Audit of the EA's newest trades from data/forward: chart (1H left, 5m right) and the facts of each trade. Usage: audit_new.py out.png"""
import csv, glob, sys, bisect
from datetime import datetime as D, timedelta as TD
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
Z = TD(hours=2); P = lambda s: D.strptime(s[:19].replace(".", "-"), "%Y-%m-%d %H:%M:%S" if s.count(":") == 2 else "%Y-%m-%d %H:%M")
C = [[P(r["time"]), *(float(r[k]) for k in ("open", "high", "low", "close"))] for r in csv.DictReader(open(glob.glob("data/forward/*_M5_*")[0]))]; ct = [c[0] for c in C]
T = list(csv.DictReader(open(glob.glob("data/forward/*trades*")[0])))
H = {}
for c in C:
    h = c[0].replace(minute=0)
    if h in H: q = H[h]; q[2] = max(q[2], c[2]); q[3] = min(q[3], c[3]); q[4] = c[4]
    else: H[h] = [h, *c[1:]]
H = list(H.values()); ht = [h[0] for h in H]
def candles(ax, b, fmt):
    for i, x in enumerate(b):
        k = "#26a69a" if x[4] >= x[1] else "#ef5350"; ax.plot([i, i], [x[3], x[2]], color=k, lw=.8); ax.add_patch(plt.Rectangle((i - .35, min(x[1], x[4])), .7, max(abs(x[4] - x[1]), .05), color=k))
    s = max(1, len(b) // 8); r = range(0, len(b), s); ax.set_xticks(r); ax.set_xticklabels([(b[i][0] + Z).strftime(fmt) for i in r], fontsize=7); ax.yaxis.tick_right(); ax.grid(alpha=.2)
fig, A = plt.subplots(len(T), 2, figsize=(20, 4.4 * len(T)), gridspec_kw=dict(width_ratios=[1, 1.5]), squeeze=False)
for (L, R), t in zip(A, T):
    o, z = P(t["open_time"]), P(t["close_time"]); d = 1 if t["direction"] == "BUY" else -1; e, sl, tp, x = (float(t[k]) for k in ("open_price", "original_sl", "original_tp", "close_price")); r = abs(e - sl)
    i, j = bisect.bisect_right(ct, o) - 1, bisect.bisect_right(ct, z) - 1; seg = C[i:j + 1]
    best = max(((c[2] - e) if d > 0 else (e - c[3])) / r for c in seg); after = C[j + 1:j + 289]
    tpl = next((c[0] + Z for c in after if (c[2] >= tp if d > 0 else c[3] <= tp)), None) if t["close_reason"] == "SL" else None
    far = max([(sl - c[3]) if d > 0 else (c[2] - sl) for c in C[j:j + 60]]) if t["close_reason"] == "SL" else None
    print(t["setup"], t["direction"], (o + Z).strftime("%a %d %b %H:%M"), "->", (z + Z).strftime("%d %b %H:%M"), f"e {e} sl {sl} tp {tp} | {t['close_reason']} {(x - e) * d / r:+.2f}R ${t['net_usd']} risk ${abs(float(t['net_usd'])) / max(.01, abs((x - e) / r)):.0f} | best {best:.2f}R | past SL 5h {far} | TP later {tpl}")
    k = bisect.bisect_right(ht, o) - 1; B = H[max(0, k - 60):k + 12]; candles(L, B, "%d %b\n%H:%M"); kk = min(k, 60); L.plot(kk, e, "k^" if d > 0 else "kv", ms=10); L.axvline(kk, color="k", ls=":", lw=.7)
    lo = max(0, i - 60); B = C[lo:min(j + 40, i + 260)]; candles(R, B, "%H:%M"); a, q = i - lo, min(j, i + 259) - lo
    R.add_patch(plt.Rectangle((a, min(e, sl)), max(q - a, 1), r, color="#ef5350", alpha=.18)); R.add_patch(plt.Rectangle((a, min(e, tp)), max(q - a, 1), abs(e - tp), color="#26a69a", alpha=.15))
    R.set_title(f"{t['setup']} {t['direction']} {(o + Z):%a %d %b %H:%M} entry {e:.1f} SL {sl:.1f} TP {tp:.1f} -> {t['close_reason']} {(z + Z):%d %b %H:%M}", loc="left", weight="bold")
plt.tight_layout(); plt.savefig(sys.argv[1], dpi=60)
