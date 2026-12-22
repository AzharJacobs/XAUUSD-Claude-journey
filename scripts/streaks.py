"""Losing streaks: where they happen and what would shorten them. MAIN + FVG together, one trade per setup at a time."""
import bisect, random
from datetime import datetime as D, timedelta as TD
import features as f, ea_replay as er, management_check as m
S, T = er.matched()
if T: X = [dict(t=t["sig"]["t"], d=t["sig"]["d"], su=t["setup"], e=t["e"], sl=t["sl"], tp=t["tp"], n=t["n_"]) for t in T if t["n_"] != 35]
else:
    X = []; busy = {}
    for s in sorted(S, key=lambda s: s["t"]):
        q = abs(s["px"] - s["sl"]); M = s["setup"] == "MAIN"
        if q > 25 or (M and s["skip"] in ("major swing", "weak zone")) or (not M and (q < 3 or s["skip"] == "against 4H trend")): continue
        if s["t"] < busy.get(s["setup"], D.min): continue
        x = dict(t=s["t"], d=s["d"], su=s["setup"], e=s["px"], sl=s["sl"], tp=s["px"] + s["d"] * (max(15, 1.5 * q) if M else 2 * q), n=0)
        busy[s["setup"]] = m.run(x["t"], x["d"], x["e"], x["sl"], x["tp"])[1] + TD(minutes=5); X.append(x)
for x in X:
    x["r"], x["end"] = m.run(x["t"], x["d"], x["e"], x["sl"], x["tp"])[:2]
    x["h"], x["hend"] = m.run(x["t"], x["d"], x["e"], x["sl"], x["tp"], part=1.3)[:2] if x["su"] == "MAIN" else (x["r"], x["end"])
X.sort(key=lambda x: x["t"]); day = lambda t: (t + f.b.SAST).date()


def stats(n, g):                                       # g: (R, close time)
    g = [a for a, _ in sorted(g, key=lambda z: z[1])]; c = p = dd = st = b = 0; big = 0
    for a in g:
        c += a; p = max(p, c); dd = max(dd, p - c)
        if a < -.01: st += 1; b = max(b, st); big += st == 5
        else: st = 0
    print(f"  {n:44} {len(g):3} tr {100 * sum(a > .01 for a in g) / len(g):3.0f}% {sum(g):+6.1f}R drop -{dd:4.1f} longest {b:2} streaks of 5+ {big}")


def rule(n, ok=None, size=None, k="r", ke="end"):
    """ok(x, done) decides on trades already CLOSED when x opens (real taken trades only)."""
    tk = []; out = []
    for x in X:
        done = sorted([y for y in tk if y[ke] < x["t"]], key=lambda y: y[ke])
        if ok and not ok(x, done): continue
        tk.append(x); out.append((x[k] * (size(x, done) if size else 1), x[ke]))
    stats(n, out)


def lost(done):
    c = 0
    for y in reversed(done):
        if y["r"] < 0: c += 1
        else: break
    return c
today = lambda x, dn: [y for y in dn if day(y["end"]) == day(x["t"])]
rule("as it is"); rule("50% off at 1.3R on MAIN", k="h", ke="hend")
for k in (1, 2, 3): rule(f"stop for the day after {k} losses that day", lambda x, dn, k=k: sum(y["r"] < 0 for y in today(x, dn)) < k)
for k in (2, 3): rule(f"stop for the day after {k} losses in a row", lambda x, dn, k=k: lost(today(x, dn)) < k)
for k, h in ((2, 24), (3, 24), (3, 48)): rule(f"pause {h}h after {k} losses in a row", lambda x, dn, k=k, h=h: not (lost(dn) >= k and x["t"] - dn[-1]["end"] < TD(hours=h)))
for h in (12, 24): rule(f"no same direction within {h}h of a loss", lambda x, dn, h=h: not any(y["r"] < 0 and y["d"] == x["d"] and x["t"] - y["end"] < TD(hours=h) for y in dn))
rule("no 3rd same direction after 2 losses in 24h", lambda x, dn: sum(y["r"] < 0 and y["d"] == x["d"] and x["t"] - y["end"] < TD(hours=24) for y in dn) < 2)
for k in (2, 3): rule(f"half risk after {k} losses in a row, until a win", size=lambda x, dn, k=k: .5 if lost(dn) >= k else 1)

print("  streaks of 4+:"); st = []
for x in sorted(X, key=lambda x: x["end"]) + [dict(r=1)]:
    if x["r"] < 0: st.append(x); continue
    if len(st) >= 4:
        a, z = min(y["t"] for y in st), max(y["end"] for y in st); i, j = bisect.bisect_left(f.mt, a), bisect.bisect_left(f.mt, z); c = f.m5[i:j + 1]
        ag = sum((c[-1][4] - c[0][1]) * y["d"] < 0 for y in st)
        print(f"   {len(st)}: {a + f.b.SAST:%d %b %H:%M} to {z + f.b.SAST:%d %b %H:%M}", "".join(("B" if y["d"] > 0 else "S") + ("f" if y["su"] == "FVG" else "") + " " for y in st), [y["n"] for y in st] if T else "", f"move {c[-1][4] - c[0][1]:+.0f} range {max(q[2] for q in c) - min(q[3] for q in c):.0f} against-move {ag}")
    st = []
af = {}
o = sorted(X, key=lambda x: x["t"])
for k in range(4):
    g = [x["r"] for x in o if lost([y for y in sorted(X, key=lambda y: y["end"]) if y["end"] < x["t"]]) == k] if k < 3 else [x["r"] for x in o if lost([y for y in sorted(X, key=lambda y: y["end"]) if y["end"] < x["t"]]) >= 3]
    print(f"  next trade after {k}{'+' if k == 3 else ''} losses in a row: {len(g)} tr {100 * sum(a > 0 for a in g) / len(g):.0f}% avg {sum(g) / len(g):+.2f}")
random.seed(1); R = [x["r"] for x in X]; L = []
for _ in range(10000):
    random.shuffle(R); s = b = 0
    for a in R: s = s + 1 if a < 0 else 0; b = max(b, s)
    L.append(b)
L.sort(); print("  shuffled order: typical longest streak", L[5000], " 1 in 20:", L[9500])
