"""Wait for the turn: after the EA's signal, enter only when a 5m candle closes past the last small 5m high (buy) / low (sell), within 1 hour.
If price is already past it at the signal, enter as normal. SL unchanged, TP by the EA's rule from the new entry. Rule fixed before the first run."""
import bisect, sys
from datetime import datetime as D, timedelta as TD
import features as f, ea_replay as er, management_check as m
W = int(sys.argv[1]) if len(sys.argv) > 1 else 12
def sig():
    S, T = er.matched()
    if T: return [dict(t=t["sig"]["t"], d=t["sig"]["d"], su=t["setup"], e=t["e"], sl=t["sl"], tp=t["tp"], n=t["n_"]) for t in T if t["n_"] != 35], True
    X = []
    for s in sorted(S, key=lambda s: s["t"]):
        q = abs(s["px"] - s["sl"]); M = s["setup"] == "MAIN"
        if q > 25 or (M and s["skip"] in ("major swing", "weak zone")) or (not M and (q < 3 or s["skip"] == "against 4H trend")): continue
        X.append(dict(t=s["t"], d=s["d"], su=s["setup"], e=s["px"], sl=s["sl"], tp=s["px"] + s["d"] * (max(15, 1.5 * q) if M else 2 * q), n=0))
    return X, False
def wait(x):
    """-> new trade dict, or a reason string"""
    i = bisect.bisect_left(f.mt, x["t"]); d = x["d"]; lv = m.swing(i, -d)
    if lv is None or (f.m5[i - 1][4] - lv) * d > 0: return dict(x, how="same")
    for y in f.m5[i:i + W]:
        if (y[3] <= x["sl"]) if d > 0 else (y[2] + f.SPR >= x["sl"]): return "SL area hit first"
        if (y[4] - lv) * d > 0:
            e = y[4] + (f.SPR if d > 0 else 0); q = abs(e - x["sl"])
            if q > 25: return "SL over $25"
            return dict(x, t=y[0] + TD(minutes=5), e=e, tp=e + d * (max(15, 1.5 * q) if x["su"] == "MAIN" else 2 * q), how="later")
    return "never turned"
def play(X, real, new):
    busy = {}; out = []
    for x in X:
        if not real and x["t"] < busy.get(x["su"], D.min): continue
        z = wait(x) if new else x
        if isinstance(z, str): out.append((x, z, None)); continue
        r, end = m.run(z["t"], z["d"], z["e"], z["sl"], z["tp"])[:2]; busy[x["su"]] = end + TD(minutes=5); out.append((x, z, r, end))
    return out
def line(n, o):
    g = [q[2] for q in sorted((q for q in o if q[2] is not None), key=lambda q: q[3])]; c = p = dd = s = b = 0
    for a in g: c += a; p = max(p, c); dd = max(dd, p - c); s = s + 1 if a < 0 else 0; b = max(b, s)
    print(f"  {n:22}{len(g):4} trades {100 * sum(a > 0 for a in g) / max(1, len(g)):3.0f}% {sum(g):+6.1f}R drop {dd:4.1f} streak {b}")
if __name__ == "__main__":
    X, real = sig(); A, B = play(X, real, 0), play(X, real, 1)
    for su in ("MAIN", "FVG", None):
        for n, o in (("now", A), ("wait for turn", B)): line(f"{su or 'ALL'} {n}", [q for q in o if su in (None, q[0]["su"])])
    if real:
        a = {q[0]["n"]: q[2] for q in A}; g = {}
        for x, z, r, *_ in B:
            k = ("WIN" if a[x["n"]] > 0 else "LOSS") + " -> " + (f"skipped ({z})" if r is None else f"{'WIN' if r > 0 else 'LOSS'} ({z['how']})"); g.setdefault(k, []).append(x["n"])
        for k in sorted(g): print("  ", k, len(g[k]), g[k])
