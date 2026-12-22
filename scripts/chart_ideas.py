"""Ideas from reading the charts, MAIN only. Demo trades, or all EA signals with GOLD_DATA=data/older."""
import bisect
from datetime import datetime, timedelta
import features as f, ea_replay as er

S, T = er.matched()
if T: X = [dict(s=t["sig"], e=t["e"], sl=t["sl"], tp=t["tp"], n=t["n_"]) for t in T if t["setup"] == "MAIN" and t["n_"] != 35]
else: X = [dict(s=s, e=s["px"], sl=s["sl"], n=0, tp=s["px"] + s["d"] * max(15, 1.5 * abs(s["px"] - s["sl"]))) for s in S if s["setup"] == "MAIN" and abs(s["px"] - s["sl"]) <= 25 and s["skip"] not in ("major swing", "weak zone")]


def run(x, cut=None, slow=None, part=None, confirm=0):
    s = x["s"]; d = s["d"]; e, sl, tp = x["e"], x["sl"], x["tp"]; i = bisect.bisect_left(f.mt, s["t"]); bad = 0
    if confirm:                                        # only enter once price breaks the signal candle's end within `confirm` candles
        sb = f.m5[i - 1]; lv = sb[2] + f.SPR if d > 0 else sb[3]
        for j in range(i, min(len(f.m5), i + confirm)):
            y = f.m5[j]
            if (y[3] <= sl) if d > 0 else (y[2] + f.SPR >= sl): return None, y[0]
            if (y[2] + f.SPR >= lv) if d > 0 else (y[3] <= lv): break
        else: return None, s["t"]
        dist = abs(tp - e); e = lv; i = j; tp = e + d * max(15, 1.5 * abs(e - sl))
    r = abs(e - sl); got = 0; left = 1; stop = sl; R = lambda p: (p - e) * d / r
    for j in range(i, len(f.m5)):
        y = f.m5[j]; h, l = (y[2], y[3]) if d > 0 else (y[2] + f.SPR, y[3] + f.SPR); c = y[4] if d > 0 else y[4] + f.SPR
        if (l <= stop) if d > 0 else (h >= stop): return got + left * R(stop), y[0]
        b = R(h if d > 0 else l)
        if part and left == 1 and b >= part: got = .5 * part; left = .5; stop = e
        if b >= R(tp): return got + left * R(tp), y[0]
        if cut:
            bad = bad + 1 if (s["level"] - y[4]) * d > 0 else 0
            if bad >= cut and left == 1: return R(c), y[0]
        if slow and left == 1 and j - i + 1 == slow[0] and R(c) < slow[1]: return got + left * R(c), y[0]
    return got + left * R(f.m5[-1][4]), f.m5[-1][0]


def show(n, g=X, **k):
    busy = datetime.min; r = []
    for x in g:
        if not T and x["s"]["t"] < busy: continue
        a, end = run(x, **k)
        if a is None: continue
        r.append(a); busy = end + timedelta(minutes=5)
    c = p = dd = st = b = 0
    for a in r: c += a; p = max(p, c); dd = max(dd, p - c); st = st + 1 if a < -.01 else 0; b = max(b, st)
    print(f"  {n:46} {len(r):3} tr win {100 * sum(a > .01 for a in r) / max(1, len(r)):3.0f}% {sum(r):+6.1f}R avg {sum(r) / max(1, len(r)):+.2f} drop -{dd:.1f} streak {b}")


show("as it is"); show("50% off at 1.2R, SL to entry", part=1.2); show("50% off at 1.3R, SL to entry", part=1.3)
for k in (1, 2, 3): show(f"cut: {k} close(s) back past the zone", cut=k)
show("cut: 2 closes back + 50% off at 1.3R", cut=2, part=1.3)
for k in ((6, 0), (12, 0), (24, 0), (12, .3)): show(f"cut: not over {k[1]}R after {k[0] * 5} min", slow=k)
for k in (1, 3, 6): show(f"wait for a break of the signal candle ({k})", confirm=k)


def wick(x):
    b = f.m5[bisect.bisect_left(f.mt, x["s"]["t"]) - 1]; q = b[2] - b[3] or 1e-9
    return ((min(b[1], b[4]) - b[3]) if x["s"]["d"] > 0 else (b[2] - max(b[1], b[4]))) / q
def speed(x): return x["s"]["bars"]
for a, z in ((0, .25), (.25, .5), (.5, 1.01)): show(f"signal candle wick {a:.0%}-{min(z, 1):.0%}", [x for x in X if a <= wick(x) < z])
for a, z in ((0, 1), (1, 4), (4, 13), (13, 99)): show(f"candles from touch to close back {a}-{z - 1}", [x for x in X if a <= speed(x) < z])
