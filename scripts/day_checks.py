"""Was the kind of day visible at entry? Only uses candles closed before the entry."""
import bisect
import days as D, features as f, ea_replay as er
S = f.b.SAST


def before(q, t, d):
    """What the day looked like when a signal came at time t, direction d."""
    c = [x for x in q["c"] if x[0] < t]
    if len(c) < 12: return None
    o, px = c[0][1], c[-1][4]; hi, lo = max(x[2] for x in c), min(x[3] for x in c); r = hi - lo
    path = sum(abs(c[k][4] - c[k - 6][4]) for k in range(6, len(c), 6)) or 1e-9
    run = c[-48:]; w = (max(x[2] for x in run) - min(x[3] for x in run)) or 1e-9
    return dict(net=(px - o) * d / r, straight=(px - o) * d / path, used=r / q["avg"], mins=len(c) * 5,
                run4=(px - run[0][1]) * d / w, move=(px - o) * d)


def table(ts, key, cuts):
    last = -9e9
    for c in cuts + [9e9]:
        g = [t for t in ts if t.get(key) is not None and last <= t[key] < c]
        if g:
            a = [t for t in g if t["o"] < f.CUTOFF]; z = [t for t in g if t["o"] >= f.CUTOFF]
            print(f"  {key} {last:6.2f}..{c:6.2f}: {len(g):2} tr {sum(t['R']>0 for t in g):2} w {sum(t['R'] for t in g):+6.2f}R | m1-2 {len(a)}/{sum(t['R']>0 for t in a)} {sum(t['R'] for t in a):+.1f} | m3 {len(z)}/{sum(t['R']>0 for t in z)} {sum(t['R'] for t in z):+.1f}  #{','.join(str(t['n_']) for t in g)}")
        last = c


if __name__ == "__main__":
    ds = D.build(); ts = []
    for q in ds:
        for t in q["trades"]:
            if t["n_"] == 35: continue
            b = before(q, t["o"].replace(second=0), t["d"]) or {}; t.update(b); t["day_eff"] = q["eff"] * t["d"]; t["day_abs"] = abs(q["eff"])
            p = q["prev"]; t["pd"] = None
            if p: t["pd"] = int((min(x[3] for x in q["c"] if x[0] < t["o"].replace(second=0)) < p["lo"][3]) if t["d"] > 0 else (max(x[2] for x in q["c"] if x[0] < t["o"].replace(second=0)) > p["hi"][2])) if b else None
            ts.append(t)
    for s in ("MAIN", "FVG"):
        g = [t for t in ts if t["setup"] == s]; print(s)
        table(g, "day_abs", [.35, .6]); table(g, "day_eff", [-.6, -.35, 0, .35, .6])
        table(g, "net", [-.6, -.3, 0, .3, .6]); table(g, "straight", [-.5, -.3, -.15, 0, .15, .3, .5]); table(g, "used", [.4, .6, .8, 1.0]); table(g, "run4", [-.8, -.6, -.4, 0, .4]); table(g, "pd", [.5])
    print("missed / not taken signals, replayed with normal TP")
    import collections; res = collections.defaultdict(list)
    for q in ds:
        for s in q["sig"]:
            if "trade" in s: continue
            r = abs(s["px"] - s["sl"]); tp = s["px"] + s["d"] * (max(15, 1.5 * r) if s["setup"] == "MAIN" else 2 * r); out = None
            for x in f.m5[bisect.bisect_left(f.mt, s["t"]):]:
                h, l = (x[2], x[3]) if s["d"] > 0 else (x[2] + f.SPR, x[3] + f.SPR)
                if (l <= s["sl"]) if s["d"] > 0 else (h >= s["sl"]): out = -1; break
                if (h >= tp) if s["d"] > 0 else (l <= tp): out = abs(tp - s["px"]) / r; break
            if out is None: continue
            s["out"] = out; k = "other trade open" if "open" in s["skip"] else "no reason found" if s["skip"] == "?" else s["skip"]; res[(s["setup"], k)].append(out)
            if s["skip"] == "?": print("   ", f"{s['t'] + S:%d %b %H:%M}", s["setup"], "BUY" if s["d"] > 0 else "SELL", f"{out:+.1f}", f.b.session(s["t"]))
    for k, v in sorted(res.items()): print(k, len(v), sum(x > 0 for x in v), f"{sum(v):+.1f}R")
