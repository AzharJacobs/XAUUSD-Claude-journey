"""Contact sheets for reading trades: left 1H (4 days before), right 5M from 6h before entry to 2h after exit (max 10h after entry). SAST."""
import sys; sys.path.insert(0, "scripts")
import bisect, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from datetime import timedelta as TD
import story as S
T = S.trades(); ns = [n for n in sorted(T) if T[n]["ok"] and n != 35]; ht = [h[0] for h in S.H]
def draw(ax, c, st):
    for i, x in enumerate(c):
        k = "#1a7f4b" if x[4] >= x[1] else "#c0392b"; ax.plot([i, i], [x[3], x[2]], color=k, lw=.7); ax.plot([i, i], [x[1], x[4]], color=k, lw=2.6 if len(c) < 110 else 1.7, solid_capstyle="butt")
    q = [i for i in range(len(c)) if (c[i][0] + S.Z).minute == 0 and (c[i][0] + S.Z).hour % st == 0]; ax.set_xticks(q); ax.set_xticklabels([(c[i][0] + S.Z).strftime("%H:%M" if st < 12 else "%d %b") for i in q], fontsize=6); ax.tick_params(axis="y", labelsize=6); ax.grid(alpha=.25)
for p in range(0, len(ns), 6):
    f, A = plt.subplots(6, 2, figsize=(15, 21), gridspec_kw=dict(width_ratios=[1, 2.1]))
    for n, (a, b) in zip(ns[p:p + 6], A):
        q = T[n]; o = q["o"] - S.Z; i = bisect.bisect_left(S.ct, o); j = bisect.bisect_right(S.ct, q["z"] - S.Z) - 1; k = bisect.bisect_left(ht, o)
        draw(a, S.H[max(0, k - 90):k], 24); a.axhline(q["zone"][0], color="b", lw=.8) if q.get("zone") else 0; a.set_title(f"#{n} 1H before entry", fontsize=8)
        s = max(0, i - 72); e = min(j + 24, i + 120); c = S.C[s:e]; draw(b, c, 1); b.axvline(i - s - .5, color="k", lw=.8, ls=":"); b.axvline(j - s + .5, color="purple", lw=.8, ls=":") if j < e else 0
        for v, col in ((q["e"], "k"), (q["sl"], "r"), (q["tp"], "g")): b.axhline(v, color=col, lw=.8, ls="--")
        b.set_title(f"#{n} {q['su']} {'BUY' if q['d'] > 0 else 'SELL'} {q['o']:%a %d %b %H:%M} -> {q['z']:%d %b %H:%M}  {q['r']:+.1f}R  (dotted: entry, exit)", fontsize=9)
    f.tight_layout(); f.savefig(f"/tmp/s/s{p // 6 + 1:02d}.png", dpi=72); plt.close(f)
