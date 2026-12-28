"""Blind read, step 3: score. A trade is dropped if a later chart in the sample shows its next hours (within 5.5 days)."""
import sys; sys.path.insert(0, "scripts")
import bisect
from datetime import timedelta as TD
from blind_make import pick, L, M, mt, Z
from blind_plans import P
SPR = L.SPR; S = dict(enumerate(pick(), 1))
clean = [n for n in S if not any(TD(0) < S[k]["t"] - S[n]["t"] <= TD(days=5.5) for k in S if k != n)]
def mine(n):
    x, p = S[n], P[n]; d, e = x["d"], x["e"]
    if p["how"] == "none": return None
    i = bisect.bisect_left(mt, x["t"]); en, sl, t1, t2 = (e + p[k] for k in ("at", "sl", "t1", "t2")); r = abs(en - sl); R = lambda v: (v - en) * d / r; live = p["how"] == "now"; half = False
    assert (en - sl) * d > 0 and (t1 - en) * d > 0 and (t2 - t1) * d >= 0, n
    for j in range(i, min(len(M), i + 288 * 6)):
        y = M[j]; bid = (y[2], y[3]); ask = (y[2] + SPR, y[3] + SPR); q = ask if d > 0 else bid; new = False
        if not live:
            if j - i >= 72: return None
            if p["how"] == "limit": hit = q[1] <= en if d > 0 else q[0] >= en; dead = bid[0] >= t1 if d > 0 else ask[1] <= t1
            else: hit = q[0] >= en if d > 0 else q[1] <= en; dead = bid[1] <= sl if d > 0 else ask[0] >= sl
            if not hit:
                if dead: return None
                continue
            live = new = True
        h, l = bid if d > 0 else ask; st = en if half else sl
        if (l <= st) if d > 0 else (h >= st): return .5 * R(t1) if half else -1.0
        if new: continue
        if not half and ((h >= t1) if d > 0 else (l <= t1)): half = True
        if half and ((h >= t2) if d > 0 else (l <= t2)): return .5 * R(t1) + .5 * R(t2)
    c = M[j][4]; return (.5 * R(t1) if half else 0) + (.5 if half else 1) * R(c)
if __name__ == "__main__":
    print("clean", len(clean), "dropped", sorted(set(S) - set(clean)))
    ea = {n: L.sim(S[n])[0] for n in S}; my = {n: mine(n) for n in S}
    def line(nm, v):
        t = [n for n in v if my[n] is not None]; print(f"{nm:24s} {len(v):2d} | EA {sum(ea[n] > 0 for n in v)} won {sum(ea[n] for n in v):+.1f}R | my plan {len(t)} filled, {sum(my[n] > 0 for n in t)} won {sum(my[n] for n in t):+.1f}R")
    line("all clean", clean); g = [n for n in clean if P[n]["ty"] in "ABD"]; line("I said should work", g); line("I said should fail", [n for n in clean if n not in g])
    for k in "ABDCEFG":
        v = [n for n in clean if P[n]["ty"] == k]
        if v: line(k, v)
    for h in ("now", "limit", "stop", "none"): line("order " + h, [n for n in clean if P[n]["how"] == h])
    for n in S: print(n, "" if n in clean else "(dropped)", (S[n]["t"] + Z).strftime("%d %b %H:%M"), S[n]["su"], "B" if S[n]["d"] > 0 else "S", P[n]["ty"], P[n]["how"], f"EA {ea[n]:+.1f}", "mine", "-" if my[n] is None else f"{my[n]:+.1f}")
    print("--- all 60 (some charts leaked later prices, direction only)"); line("all", list(S)); line("should work", [n for n in S if P[n]["ty"] in "ABD"]); line("should fail", [n for n in S if P[n]["ty"] not in "ABD"])
    for k in "ABDCEFG": line(k, [n for n in S if P[n]["ty"] == k])
    for h in ("now", "limit", "stop", "none"): line("order " + h, [n for n in S if P[n]["how"] == h])
    import json; json.dump([dict(n=n, t=(S[n]["t"] + Z).strftime("%Y-%m-%d %H:%M"), su=S[n]["su"], d=S[n]["d"], ea=ea[n], my=my[n], fair=n in clean, **P[n]) for n in S], open("journal/blind_read.json", "w"))
