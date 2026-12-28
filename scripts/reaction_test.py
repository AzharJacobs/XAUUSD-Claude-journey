"""Does the first 30 minutes show whether a trade works? Rule fixed once from the journal: +0.5R touched within 30 min of entry (6 candles)."""
import contextlib, io, bisect
with contextlib.redirect_stdout(io.StringIO()): import lesson_tests as L
f, M, SPR = L.f, L.M, L.SPR
def react(x):
    d, e = x["d"], x["e"]; r = abs(e - x["sl"]); i = bisect.bisect_left(f.mt, x["t"]); return max(((c[2] - e) if d > 0 else (e - c[3] - SPR)) / r for c in M[i:i + 6])
def cut(x):
    r0, end = L.sim(x); i = bisect.bisect_left(f.mt, x["t"]); k = M[min(i + 5, len(M) - 1)]
    if end <= k[0] or react(x) >= .5: return r0, end
    c = k[4] if x["d"] > 0 else k[4] + SPR; return (c - x["e"]) * x["d"] / abs(x["e"] - x["sl"]), k[0]
o = L.play(); per = [("", 1, 12)] if L.real else [(" Jan-Sep", 1, 9), (" Jan-May", 1, 5), (" Jun-Sep", 6, 9)]
for g, a, b in per:
    v = [q for q in o if a <= q[0]["t"].month <= b]
    for nm, s in (("fast", [q for q in v if react(q[0]) >= .5]), ("slow", [q for q in v if react(q[0]) < .5])): print(f"{g:9s}{nm} {len(s):3d} trades {100 * sum(q[2] > 0 for q in s) / len(s):.0f}% won {sum(q[2] for q in s):+.1f}R")
    s = [(cut(q[0])[0]) for q in v]; print(f"{g:9s}close slow ones after 30 min: {sum(s):+.1f}R  (EA {sum(q[2] for q in v):+.1f}R)")
