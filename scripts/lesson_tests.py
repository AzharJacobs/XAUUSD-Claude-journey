"""Small lesson changes from the journal, one at a time, on demo and on Jan-Sep (different data). Settings fixed before the first run."""
import bisect
from datetime import datetime as D, timedelta as TD
import features as f, wait_turn as w
M, SPR = f.m5, f.SPR; X, real = w.sig(); Z = TD(hours=2)
def sim(x, run=None, weekend=False):
    """run: None = full TP as the EA. Else half at TP, SL to entry, rest to `run` R, max 24h after TP"""
    d, e, sl, tp = x["d"], x["e"], x["sl"], x["tp"]; r = abs(e - sl); R = lambda v: (v - e) * d / r; i = bisect.bisect_left(f.mt, x["t"]); got = 0; left = 1; st = sl; t1 = None
    for j in range(i, len(M)):
        y = M[j]; h, l = (y[2], y[3]) if d > 0 else (y[2] + SPR, y[3] + SPR); c = y[4] if d > 0 else y[4] + SPR; loc = y[0] + Z
        if (l <= st) if d > 0 else (h >= st): return got + left * R(st), y[0]
        if t1 is None and ((h >= tp) if d > 0 else (l <= tp)):
            if run is None or run <= R(tp) + .3: return R(tp), y[0]
            got = .5 * R(tp); left = .5; st = e; t1 = y[0]
        elif t1 and R(h if d > 0 else l) >= run: return got + left * run, y[0]
        elif t1 and y[0] - t1 >= TD(hours=24): return got + left * R(c), y[0]
        if weekend and loc.weekday() == 4 and loc.hour >= 22: return got + left * R(c), y[0]
    return got + left * R(M[-1][4]), M[-1][0]
def slide(x):
    """steady one-way move into the entry: 3h window, at least 1.5x the usual 1H range, took 1h+, biggest pullback under 35%"""
    d = x["d"]; i = bisect.bisect_left(f.mt, x["t"]); b = M[max(0, i - 36):i]; hi = max(range(len(b)), key=lambda k: b[k][2] if d > 0 else -b[k][3]); s = b[hi:]
    a = b[hi][2] if d > 0 else b[hi][3]; lo = max(range(len(s)), key=lambda k: -s[k][3] if d > 0 else s[k][2]); z = s[lo][3] if d > 0 else s[lo][2]; mv = (a - z) * d
    q = M[max(0, i - 24 * 12):i]; atr = sum(max(c[2] for c in q[k:k + 12]) - min(c[3] for c in q[k:k + 12]) for k in range(0, len(q) - 11, 12)) / max(1, len(q) // 12)
    ext = a; back = 0
    for c in s[1:lo + 1]:
        back = max(back, ((c[2] - ext) if d > 0 else (ext - c[3])) if (ext - a) * d < 0 else 0); v = c[3] if d > 0 else c[2]
        if (ext - v) * d > 0: ext = v
    return mv >= 1.5 * atr and lo >= 12 and back <= .35 * mv
def play(ok=None, own=False, **k):
    busy = {}; o = []; op = []
    for x in X:
        if not real and x["t"] < busy.get(x["su"], D.min): continue
        if ok and not ok(x): continue
        if own and any(q["d"] != x["d"] and q["end"] > x["t"] for q in op): continue
        r, end = sim(x, **k); busy[x["su"]] = end + TD(minutes=5); op.append(dict(x, end=end)); o.append((x, x, r, end))
    return o
A = lambda n, o: (w.line(n, o) if real else [w.line(n + g, [q for q in o if a <= q[0]["t"].month <= b]) for g, a, b in (("  Jan-Sep", 1, 9), ("   Jan-May", 1, 5), ("   Jun-Sep", 6, 9))])
A("0 EA now", play()); A("1 half at TP, run to 3R", play(run=3)); A("1b ... to 4R", play(run=4)); A("2 skip steady slides", play(ok=lambda x: not slide(x)))
A("3 not against own trade", play(own=True)); A("4 skip SL over $15", play(ok=lambda x: abs(x["e"] - x["sl"]) <= 15)); A("5 out before weekend", play(weekend=True))
if real: print("slides skipped:", [(x["n"], round(sim(x)[0], 1)) for x in X if slide(x)])
