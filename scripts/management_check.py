"""What if the trade was managed differently? Replays real trades (and, with GOLD_DATA=data/older, every EA signal) on 5M candles.
SL is always checked first inside a candle, so results lean to the careful side."""
import bisect, sys
from collections import OrderedDict
from datetime import datetime, timedelta
import features as f


def swing(i, d, k=2):
    """Last confirmed 5M swing low (buys) or high (sells) before candle i."""
    for j in range(i - k - 1, max(k, i - 60), -1):
        v = f.m5[j][3] if d > 0 else f.m5[j][2]
        if all((f.m5[j + q][3] >= v) if d > 0 else (f.m5[j + q][2] <= v) for q in range(-k, k + 1)): return v
    return None


def run(tm, d, e, sl, tp, part=None, be=None, size=.5, runner=None, trail=False, tmax=None, lock=0.0):
    """part: take `size` off at this many R and move SL to entry (+lock R). be: only move SL. runner: TP multiple for the rest."""
    r = abs(e - sl); t1 = e + d * r * part if part else None; end = e + d * abs(tp - e) * (runner or 1)
    got = 0.0; left = 1.0; stop = sl; i = bisect.bisect_left(f.mt, tm.replace(second=0)); R = lambda p: (p - e) * d / r
    for j in range(i, len(f.m5)):
        x = f.m5[j]; h, l = (x[2], x[3]) if d > 0 else (x[2] + f.SPR, x[3] + f.SPR)
        if (l <= stop) if d > 0 else (h >= stop): return got + left * R(stop), x[0]
        best = h if d > 0 else l
        if t1 and left == 1 and R(best) >= part:
            got += size * part; left -= size; stop = e + d * r * lock
        if be and R(best) >= be and (stop - e) * d < lock * r: stop = e + d * r * lock
        if R(best) >= R(end): return got + left * R(end), x[0]
        if trail and left < 1:
            s = swing(j, d)
            if s and (s - stop) * d > 0 and (x[4] - s) * d > 0: stop = s
        if tmax and x[0] - f.m5[i][0] >= timedelta(minutes=tmax): return got + left * R(x[4]), x[0]
    return got + left * R(f.m5[-1][4]), f.m5[-1][0]


V = OrderedDict([("As it is", {}), ("SL to entry at +1R", dict(be=1)), ("SL to entry at +1.3R", dict(be=1.3)),
    ("50% off at +1R, SL to entry", dict(part=1)), ("50% off at +1R, rest 1.5x TP", dict(part=1, runner=1.5)), ("50% off at +1R, rest trails", dict(part=1, runner=9, trail=True)),
    ("50% off at +1.3R, SL to entry", dict(part=1.3)), ("50% off at +1.5R, rest 2x TP", dict(part=1.5, runner=2)), ("50% off at +1.5R, rest trails", dict(part=1.5, runner=9, trail=True)),
    ("50% off at +1R, SL stays -0.5R", dict(part=1, lock=-.5)), ("Close after 4 hours", dict(tmax=240)), ("Close after 8 hours", dict(tmax=480))])


def load():
    from features import features
    T = [dict(t=t["o"], d=t["d"], e=t["e"], sl=t["sl"], tp=t["tp"], setup=t["setup"], n=t["n_"], real=t["R"]) for t in features() if t["n_"] != 35]
    if T: return T
    import ea_replay as er
    out = []
    for s in er.signals():
        r = abs(s["px"] - s["sl"])
        if s["skip"]: continue
        out.append(dict(t=s["t"], d=s["d"], e=s["px"], sl=s["sl"], tp=s["px"] + s["d"] * (max(15, 1.5 * r) if s["setup"] == "MAIN" else 2 * r), setup=s["setup"], n=0))
    return out


def table(T, one):
    for su in ("MAIN", "FVG"):
        print("\n" + su)
        for n, kw in V.items():
            busy = datetime.min; r = []
            for t in [x for x in T if x["setup"] == su]:
                if one and t["t"] < busy: continue
                x, end = run(t["t"], t["d"], t["e"], t["sl"], t["tp"], **kw); r.append(x); busy = end + timedelta(minutes=5)
            c = p = dd = st = b = 0
            for x in r: c += x; p = max(p, c); dd = max(dd, p - c); st = st + 1 if x < -.01 else 0; b = max(b, st)
            print(f"  {n:32} {len(r):3} tr  win {100 * sum(x > .01 for x in r) / len(r):3.0f}%  {sum(r):+6.1f}R  avg {sum(r) / len(r):+.2f}  worst drop -{dd:.1f}R  losing streak {b}")


if __name__ == "__main__": table(load(), "one" in sys.argv)
