"""Draws one sheet per 4 trades: 1H on the left, 5M on the right. Saved in journal/charts/."""
import bisect, os
from datetime import timedelta
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import features as f

INK, MUTE, GRID, UP, DOWN, SL, TP, LV = "#0b0b0b", "#898781", "#e1e0d9", "#2a78d6", "#52514e", "#d03b3b", "#0ca30c", "#eb6834"


def candles(ax, c, w):
    for x, (t, o, h, l, cl) in enumerate(c):
        up = cl >= o; col = UP if up else DOWN
        ax.plot([x, x], [l, h], color=col, lw=.7, zorder=2)
        ax.add_patch(Rectangle((x - w / 2, min(o, cl)), w, max(abs(cl - o), .02), fc="#fcfcfb" if up else col, ec=col, lw=.7, zorder=3))


def ticks(ax, c, n, fmt):
    idx = list(range(0, len(c), max(1, len(c) // n)))
    ax.set_xticks(idx); ax.set_xticklabels([(c[i][0] + f.b.SAST).strftime(fmt) for i in idx], fontsize=7, color=MUTE)
    ax.tick_params(axis="y", labelsize=7, colors=MUTE, length=0); ax.tick_params(axis="x", length=0)
    ax.grid(axis="y", color=GRID, lw=.5); ax.set_axisbelow(True)
    for s in ax.spines.values(): s.set_visible(False)


def main():
    out = os.path.join(f.b.ROOT, "journal", "charts"); os.makedirs(out, exist_ok=True)
    ts = f.features()
    a_, b_ = [t for t in ts if t["o"] < f.CUTOFF], [t for t in ts if t["o"] >= f.CUTOFF]
    for g in [x[p:p + 4] for x in (a_, b_) for p in range(0, len(x), 4)]:
        fig, axs = plt.subplots(len(g), 2, figsize=(15, 4.1 * len(g)), gridspec_kw=dict(width_ratios=[1, 1.7]), squeeze=False)
        fig.patch.set_facecolor("#fcfcfb")
        for (a, m), t in zip(axs, g):
            i = bisect.bisect_right(f.ht, t["o"] - f.b.H) - 1; s = max(0, i - 95)
            hc = [(x[0], (f.h1[k - 1][3] if k else x[3]), x[1], x[2], x[3]) for k, x in enumerate(f.h1[:i + 1])][s:]
            candles(a, hc, .7); a.plot(range(len(hc)), f.ema[s:i + 1], color=LV, lw=1.3)
            j = bisect.bisect_left(f.mt, t["o"].replace(second=0)); e = bisect.bisect_left(f.mt, t["c"])
            s5, e5 = max(0, j - 60), min(len(f.m5), min(e, j + 200) + 36)
            mc = f.m5[s5:e5]; candles(m, mc, .7); x0 = j - s5
            for ax in (a, m):
                ax.set_facecolor("#fcfcfb")
                ax.axhline(t["e"], color=INK, lw=.8, ls="--")
            for v, col, n in ((t["sl"], SL, "SL"), (t["tp"], TP, "TP"), (t["e"], INK, "Entry")):
                m.plot([x0, len(mc)], [v, v], color=col, lw=1.2); m.text(len(mc) + .5, v, n, fontsize=8, color=INK, va="center")
            if t["zone"]: m.plot([0, x0], [t["zone"]["level"]] * 2, color=LV, lw=1.2); m.text(0, t["zone"]["level"], "zone", fontsize=8, color=INK, va="bottom")
            m.axvline(x0 - .5, color=MUTE, lw=.7)
            if e < e5: m.plot(e - 1 - s5, t["x"], "o", ms=8, color=INK, mec="#fcfcfb", mew=1.5, zorder=5)
            ticks(a, hc, 5, "%d %b"); ticks(m, mc, 8, "%d %H:%M")
            a.set_title(f"#{t['n_']}  1H before entry, EMA50 (orange)", fontsize=9, loc="left", color=INK)
            m.set_title(f"#{t['n_']}  {(t['o'] + f.b.SAST):%d %b %H:%M} SAST  {t['setup']} {t['dir']}  {t['ses']}  {t['R']:+.2f}R", fontsize=10, loc="left", color=INK, weight="bold")
        fig.tight_layout(); fig.savefig(os.path.join(out, f"trades_{g[0]['n_']:02}-{g[-1]['n_']:02}.png"), dpi=72); plt.close(fig)


if __name__ == "__main__":
    main()
