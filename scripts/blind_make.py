"""Blind read, step 1: 60 random EA trades from Jan-Sep, cut at the entry. Date hidden, prices shown as $ from entry. Run with GOLD_DATA=data/older GOLD_SPREAD=0.28"""
import sys; sys.path.insert(0, "scripts")
import bisect, contextlib, io, json, random
from datetime import timedelta as TD
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
with contextlib.redirect_stdout(io.StringIO()): import lesson_tests as L
M, mt, Z = L.M, L.f.mt, TD(hours=2)
def pool(): return [q[0] for q in L.play() if bisect.bisect_left(mt, q[0]["t"]) > 1300]
def pick(): p = pool(); random.Random(2812).shuffle(p); return p[:60]
def hours(c):
    H = []
    for x in c:
        h = x[0].replace(minute=0)
        if H and H[-1][0] == h: q = H[-1]; q[2] = max(q[2], x[2]); q[3] = min(q[3], x[3]); q[4] = x[4]
        else: H.append([h, *x[1:5]])
    return H
def draw(ax, c, e, lab, w):
    for i, x in enumerate(c):
        k = "#1a7f4b" if x[4] >= x[1] else "#c0392b"; ax.plot([i, i], [x[3] - e, x[2] - e], color=k, lw=.7); ax.plot([i, i], [x[1] - e, x[4] - e], color=k, lw=w, solid_capstyle="butt")
    ax.set_xticks([i for i, _ in lab]); ax.set_xticklabels([s for _, s in lab], fontsize=6); ax.tick_params(axis="y", labelsize=7); ax.grid(alpha=.3); ax.yaxis.set_major_locator(plt.MaxNLocator(12))
if __name__ == "__main__":
    S = pick(); print(len(pool()), "in pool;", sorted(S[0]))
    for p in range(0, 60, 6):
        f, A = plt.subplots(6, 2, figsize=(15, 21), gridspec_kw=dict(width_ratios=[1, 1.7]))
        for n, (x, (a, b)) in enumerate(zip(S[p:p + 6], A), p + 1):
            i = bisect.bisect_left(mt, x["t"]); e = x["e"]; h = hours(M[i - 1200:i])[-90:]; c = M[i - 96:i]; assert c[-1][0] < x["t"]
            draw(a, h, e, [(k, (v[0] + Z).strftime("%a")) for k, v in enumerate(h) if (v[0] + Z).hour == 8], 2.4)
            draw(b, c, e, [(k, (v[0] + Z).strftime("%H:%M")) for k, v in enumerate(c) if v[0].minute == 0], 3)
            for v, col in ((x["e"], "k"), (x["sl"], "r"), (x["tp"], "g")): b.axhline(v - e, color=col, lw=.8, ls="--")
            b.set_xlim(-1, 100); o = x["t"] + Z
            b.set_title(f"B{n} {x['su']} {'BUY' if x['d'] > 0 else 'SELL'} {o:%a %H:%M}   SL {x['sl'] - e:+.1f}  TP {x['tp'] - e:+.1f}", fontsize=9)
        f.tight_layout(); f.savefig(f"/tmp/b/b{p // 6 + 1:02d}.png", dpi=72); plt.close(f)
