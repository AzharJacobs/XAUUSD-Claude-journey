"""Facts and charts for every trading day (SAST calendar day). Charts go to journal/days/."""
import bisect, os
from datetime import timedelta
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import features as f, ea_replay as er
from chart_trades import candles, ticks, INK, MUTE, SL, TP, LV

S = f.b.SAST


def build():
    sig, T = er.matched(); D = {}
    for x in f.m5: D.setdefault((x[0] + S).date(), []).append(x)
    days = []; hist = []
    for d, c in sorted(D.items()):
        if len(c) < 60: continue
        o, cl = c[0][1], c[-1][4]; hi = max(c, key=lambda x: x[2]); lo = min(c, key=lambda x: x[3]); r = hi[2] - lo[3]
        ses = {}
        for x in c: ses.setdefault(f.b.session(x[0]), []).append(x)
        q = dict(d=d, c=c, o=o, cl=cl, hi=hi, lo=lo, r=r, avg=sum(hist[-10:]) / len(hist[-10:]) if hist else r, prev=days[-1] if days else None,
                 ses={k: (v[-1][4] - v[0][1], max(y[2] for y in v) - min(y[3] for y in v)) for k, v in ses.items()},
                 trades=[t for t in T if (t["o"] + S).date() == d], sig=[s for s in sig if (s["t"] + S).date() == d])
        big = sorted(c, key=lambda x: -(x[2] - x[3]))[:2]; q["big"] = [((x[0] + S).strftime("%H:%M"), x[4] - x[1], x[2] - x[3]) for x in big]
        # efficiency: net move / range, and where it closed in the range
        q["eff"] = (cl - o) / r; q["pos"] = (cl - lo[3]) / r
        hist.append(r); days.append(q)
    return days


def main():
    out = os.path.join(f.b.ROOT, "journal", "days"); os.makedirs(out, exist_ok=True); days = build()
    for p in range(0, len(days), 4):
        g = days[p:p + 4]; fig, axs = plt.subplots(len(g), 2, figsize=(17, 4.3 * len(g)), gridspec_kw=dict(width_ratios=[1, 2.6]), squeeze=False); fig.patch.set_facecolor("#fcfcfb")
        for (a, m), q in zip(axs, g):
            c = q["c"]; e = bisect.bisect_left(f.ht, c[0][0]); s = max(0, e - 120); e2 = bisect.bisect_right(f.ht, c[-1][0])
            hc = [(x[0], x[1], x[2], x[3], x[4]) for x in er.h1[s:e2]]; candles(a, hc, .7); a.plot(range(len(hc)), f.ema[s:e2], color=LV, lw=1.2); a.axvspan(e - s - .5, len(hc) - .5, color="#cce3fd", alpha=.45, lw=0)
            candles(m, c, .7); idx = {x[0]: i for i, x in enumerate(c)}
            for ax in (a, m): ax.set_facecolor("#fcfcfb")
            last = None; y0 = q["lo"][3] - q["r"] * .05
            for i, x in enumerate(c):
                k = f.b.session(x[0])
                if k != last: m.axvline(i - .5, color=MUTE, lw=.8, ls=":"); m.text(i, y0, k, fontsize=8, color=MUTE); last = k
            if q["prev"]:
                for v, n in ((q["prev"]["hi"][2], "prev high"), (q["prev"]["lo"][3], "prev low")):
                    if q["lo"][3] - q["r"] * .3 < v < q["hi"][2] + q["r"] * .3: m.axhline(v, color=MUTE, lw=1, ls="--"); m.text(len(c), v, n, fontsize=8, color=INK, va="center")
            for t in q["trades"]:
                i = idx.get(t["o"].replace(second=0), 0); j = bisect.bisect_right([x[0] for x in c], t["c"]) - 1
                m.plot(i - .5, t["e"], "^" if t["d"] > 0 else "v", ms=10, color=INK, mec="#fcfcfb", zorder=6)
                m.plot([i - .5, j], [t["e"], t["x"] if (t["c"] + S).date() == q["d"] else c[-1][4]], color=TP if t["R"] > 0 else SL, lw=1.6, zorder=5)
                m.text(i, t["e"], f"  #{t['n_']} {t['setup']} {t['R']:+.1f}R", fontsize=9, color=INK, weight="bold", zorder=7, bbox=dict(fc="#fcfcfb", ec="none", alpha=.75, pad=.5))
            ticks(a, hc, 6, "%d %b"); ticks(m, c, 12, "%H:%M")
            a.set_title("1H, last 5 days (this day shaded), EMA50 orange", fontsize=9, loc="left", color=INK); m.set_title(f"{q['d']:%a %d %b}   range \\${q['r']:.0f} (usual \\${q['avg']:.0f})   {q['cl'] - q['o']:+.0f}", fontsize=11, loc="left", color=INK, weight="bold")
        fig.tight_layout(); fig.savefig(os.path.join(out, f"{g[0]['d']}_to_{g[-1]['d']}.png"), dpi=68); plt.close(fig)


if __name__ == "__main__":
    main()
    for q in build():
        p = q["prev"]; pb = "" if not p else ("tookPH " if q["hi"][2] > p["hi"][2] else "") + ("tookPL" if q["lo"][3] < p["lo"][3] else "")
        print(f"{q['d']:%a %d %b} o{q['o']:.0f} h{q['hi'][2]:.0f}@{(q['hi'][0]+S):%H:%M} l{q['lo'][3]:.0f}@{(q['lo'][0]+S):%H:%M} c{q['cl']:.0f} net{q['cl']-q['o']:+.0f} r{q['r']:.0f}/{q['avg']:.0f} eff{q['eff']:+.2f} pos{q['pos']:.2f} {pb} | " +
              " ".join(f"{k}{v[0]:+.0f}({v[1]:.0f})" for k, v in q["ses"].items()) + " | big " + " ".join(f"{a}{b:+.0f}" for a, b, _ in q["big"]) + " | " +
              " ".join(f"#{t['n_']}{t['R']:+.1f}" for t in q["trades"]) + " | " + "; ".join(f"{(s['t']+S):%H:%M}{s['setup'][0]}{'B' if s['d']>0 else 'S'}:{s['skip']}" for s in q["sig"] if "trade" not in s and s["skip"] not in ("weak zone", "major swing", "against 4H trend")))
