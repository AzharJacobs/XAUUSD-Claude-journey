"""The v1.4 filters agreed on 1 Oct 2026 or earlier, before most of these trades: (1) trade only if today's range so far is
at least 3.6x the average 1H candle (24h), (2) no FVG from 09:00 to 13:59 SAST (server hours 7-11). Server day starts 02:00 SAST."""
import bisect, sys
from datetime import datetime
import features as f


def dr(t):
    i = bisect.bisect_left(f.mt, t.replace(hour=0, minute=0, second=0)); j = bisect.bisect_left(f.mt, t.replace(second=0))
    c = f.m5[i:j]
    return ((max(x[2] for x in c) - min(x[3] for x in c)) if c else 0) / f.atr_h1(t)


def p(n, g):
    g = sorted(g, key=lambda x: x[0]); r = [x[1] for x in g]; c = pk = dd = 0
    for x in r: c += x; pk = max(pk, c); dd = max(dd, pk - c)
    m = lambda a, b: sum(x[1] for x in g if a <= x[0] < b)
    D = datetime; print(f"{n:38} {len(r):3} trades {sum(x > 0 for x in r):3} wins {100 * sum(x > 0 for x in r) / max(1, len(r)):3.0f}% {sum(r):+6.2f}R avg {sum(r) / max(1, len(r)):+.2f} worst drop -{dd:.1f}R | from 1 Oct 13:21 on {sum(x[1] for x in g if x[0] >= D(2026,10,1,13,21)):+.1f} | m1 {m(D(2026,9,1),D(2026,10,28)):+.1f} m2 {m(D(2026,10,28),f.CUTOFF):+.1f} m3 {m(f.CUTOFF,D(2027,1,1)):+.1f}")


if __name__ == "__main__":
    T = [t for t in f.features() if t["n_"] != 35]
    for t in T: t["dr"] = dr(t["o"]); t["quiet"] = t["dr"] < 3.6; t["ldn"] = t["setup"] == "FVG" and 7 <= t["o"].hour <= 11
    q = lambda h: [(t["o"], t["R"]) for t in T if h(t)]
    p("All real trades (v1.3)", q(lambda t: 1)); p("Kept by v1.4", q(lambda t: not t["quiet"] and not t["ldn"])); p("Skipped by v1.4", q(lambda t: t["quiet"] or t["ldn"]))
    p("  skipped: quiet", q(lambda t: t["quiet"])); p("  skipped: FVG in London hours", q(lambda t: t["ldn"]))
    for s in ("MAIN", "FVG"): p(f"  {s} kept", q(lambda t: t["setup"] == s and not t["quiet"] and not t["ldn"])); p(f"  {s} skipped", q(lambda t: t["setup"] == s and (t["quiet"] or t["ldn"])))
    for z in ("Asia", "London", "NY"): p(f"  MAIN {z} quiet", q(lambda t: t["setup"] == "MAIN" and t["ses"] == z and t["quiet"])); p(f"  MAIN {z} active", q(lambda t: t["setup"] == "MAIN" and t["ses"] == z and not t["quiet"]))
    for c in (3.0, 3.3, 3.6, 4.0, 4.5): p(f"  quiet cut-off {c}", q(lambda t: t["dr"] >= c and not t["ldn"]))
    print("skipped trades", [(t["n_"], round(t["R"], 1)) for t in T if t["quiet"] or t["ldn"]])
