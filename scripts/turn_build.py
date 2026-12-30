"""How a turn is built after the first bounce. Uses turns.cands(). A = usual 1H candle.
Path from extreme X: first bounce to P, then a retest (gives back half or more of the bounce without breaking X), then P breaks.
Entry 1 = first 5M close away again after the retest, SL $1 past X. Entry 2 = 5M close past P, SL $1 past the retest. Target 2R, spread paid, SL counted first. Luck = 33%."""
import sys; sys.path.insert(0, "scripts")
import statistics as st
import turns as T
from management_check import run
M, S = T.M, T.f.SPR; C = T.cands()
def path(c):
    s, X, A, xi, i = c["s"], c["X"], c["A"], c["xi"], c["i"]; P = min([y[3] for y in M[xi + 1:i + 1]] + [M[i][4]]) if s > 0 else max([y[2] for y in M[xi + 1:i + 1]] + [M[i][4]]); R = None; e1 = None; pj = i
    for j in range(i + 1, min(len(M), i + 288)):
        y = M[j]; far = y[2] if s > 0 else y[3]; near = y[3] if s > 0 else y[2]
        if (far - X) * s >= 0: return dict(kind="broke", e1=e1, j=j)
        if R is None:
            if (P - near) * s > 0: P = near; pj = j
            if (far - P) * s >= .5 * abs(X - P): R = far; rj = j
        else:
            if (far - R) * s > 0: R = far; rj = j
        if R is not None and e1 is None and (y[4] - y[1]) * s < 0 and j > pj: e1 = (j + 1, y[4])
        if R is not None and (P - y[4]) * s > 0: return dict(kind="built", R=R, P=P, e1=e1, e2=(j + 1, y[4]), depth=abs(R - P) / abs(X - P), wait=(j - xi) * 5, j=j)
        if R is None and (X - y[4]) * s >= 2.5 * A: return dict(kind="straight", e1=None, j=j)
    return dict(kind="none", e1=e1, j=j)
def tr(e, sl, d):
    if e is None or e[0] >= len(M): return None
    k, px = e; px += S if d > 0 else 0; q = abs(px - sl)
    return run(M[k][0], d, px, sl, px + 2 * d * q)[0] if 3 <= q <= 25 else None
for c in C: c["p"] = path(c); d = -c["s"]; c["r1"] = tr(c["p"]["e1"], c["X"] + c["s"], d); c["r2"] = tr(c["p"].get("e2"), c["p"]["R"] + c["s"], d) if c["p"]["kind"] == "built" else None
if __name__ == "__main__":
    n = len(C); K = {k: [c for c in C if c["p"]["kind"] == k] for k in ("built", "straight", "broke", "none")}
    print(n, "first bounces:", {k: f"{len(v)} ({100 * len(v) / n:.0f}%)" for k, v in K.items()})
    t = [c for c in C if c["res"]]; print("real turns", len(t), {k: f"{100 * sum(c['p']['kind'] == k for c in t) / len(t):.0f}%" for k in K})
    b = [c for c in t if c["p"]["kind"] == "built"]; print("built turns: retest gives back", f"{100 * st.median(c['p']['depth'] for c in b):.0f}% of the bounce, {st.median(c['p']['wait'] for c in b):.0f} min from extreme to the break")
    print("after it is built, turned:", f"{100 * sum(c['res'] for c in K['built']) / len(K['built']):.0f}%")
    for nm, k in (("entry on the retest", "r1"), ("entry on the break", "r2")):
        for gn, g in (("all", lambda c: 1), ("with 4H trend", lambda c: c["trend"]), ("against it", lambda c: not c["trend"]), ("inside the 2-day range", lambda c: c["lower"] >= 1.5), ("2+ old levels", lambda c: c["n"] >= 2), ("flip held 2+ times, with trend", lambda c: c["flip"] >= 2 and c["trend"])):
            v = [c[k] for c in C if c[k] is not None and g(c)]
            print(f"  {nm:20s} {gn:32s}{len(v):4d} {100 * sum(r > 0 for r in v) / max(1, len(v)):3.0f}% {sum(v):+6.1f}R")
