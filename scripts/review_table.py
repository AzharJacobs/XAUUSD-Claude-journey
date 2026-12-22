"""Per-trade table for the TradingView review: best R reached, and the result with 50% off at +1.3R (MAIN)."""
import sys, bisect
from datetime import datetime as D
import features as f, ea_replay as er, management_check as m
S, T = er.matched(); T = [t for t in T if t["n_"] != 35]
P = [("28 Sep-9 Oct", D(2026,9,28), D(2026,10,10)), ("12-21 Oct", D(2026,10,12), D(2026,10,22)), ("22-23 Oct", D(2026,10,22), D(2026,10,25)), ("26-29 Oct", D(2026,10,25), D(2026,10,30)),
     ("30 Oct-4 Nov", D(2026,10,30), D(2026,11,5)), ("5-8 Nov", D(2026,11,5), D(2026,11,9)), ("9-20 Nov", D(2026,11,9), D(2026,11,21)), ("23 Nov-8 Dec", D(2026,11,21), D(2026,12,9)), ("9-18 Dec", D(2026,12,9), D(2026,12,20))]
rows = []
for t in T:
    s = t["sig"]; d = s["d"]; r = abs(t["e"] - t["sl"]); full, end = m.run(s["t"], d, t["e"], t["sl"], t["tp"])[:2]
    half = m.run(s["t"], d, t["e"], t["sl"], t["tp"], part=1.3)[0] if t["setup"] == "MAIN" else full
    i = bisect.bisect_left(f.mt, s["t"]); best = 0
    while i < len(f.m5) and f.m5[i][0] <= end:
        x = f.m5[i]; best = max(best, ((x[2] - t["e"]) if d > 0 else (t["e"] - x[3] - f.SPR)) / r); i += 1
    rows.append((t["n_"], s["t"] + f.b.SAST, t["setup"], d, full, best, half))
if __name__ == "__main__":
    for n, tm, st, d, a, b, h in rows: print(f"| {n} | {tm:%d %b %H:%M} | {st} | {'BUY' if d > 0 else 'SELL'} | {a:+.2f} | {b:.1f} | {h:+.2f} |")
    print()
    for nm, a, z in P:
        g = [r for r in rows if a <= r[1] < z]; q = lambda G: f"{len(G)} tr {sum(r[4] > 0 for r in G)} w {sum(r[4] for r in G):+.1f}R"
        print(nm, "| all", q(g), "| BUY", q([r for r in g if r[3] > 0]), "| SELL", q([r for r in g if r[3] < 0]), "| MAIN", q([r for r in g if r[2] == "MAIN"]))
    L = [r for r in rows if r[4] <= 0]; print("losers", len(L), "best<0.5R:", [r[0] for r in L if r[5] < .5], "0.5-1.3:", sum(.5 <= r[5] < 1.3 for r in L), ">=1.3:", [r[0] for r in L if r[5] >= 1.3])
    print("total", round(sum(r[4] for r in rows), 2), "with half", round(sum(r[6] for r in rows), 2))
