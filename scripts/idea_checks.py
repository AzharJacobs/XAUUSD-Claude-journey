"""Checks the day-journal ideas on signals the EA did NOT trade (they were not used to find the ideas)."""
import bisect
import days as D, features as f, ea_replay as er
from day_checks import before


def outcome(s, m=1.0):
    r = abs(s["px"] - s["sl"]); tp = s["px"] + s["d"] * m * (max(15, 1.5 * r) if s["setup"] == "MAIN" else 2 * r)
    for x in f.m5[bisect.bisect_left(f.mt, s["t"]):]:
        h, l = (x[2], x[3]) if s["d"] > 0 else (x[2] + f.SPR, x[3] + f.SPR)
        if (l <= s["sl"]) if s["d"] > 0 else (h >= s["sl"]): return -1.0, x[0]
        if (h >= tp) if s["d"] > 0 else (l <= tp): return abs(tp - s["px"]) / r, x[0]
    return None, None


def load():
    out = []
    for q in D.build():
        for s in q["sig"]:
            s["R"], s["end"] = outcome(s); s["R15"], s["end15"] = outcome(s, 1.5)
            if s["R"] is None: continue
            s.update(before(q, s["t"], s["d"]) or dict(used=None, net=None, straight=None)); s["ses"] = f.b.session(s["t"]); s["taken"] = "trade" in s; s["day"] = q["d"]; out.append(s)
    return out


def show(n, g, k="R"):
    def p(x): return f"{len(x):3} sig {sum(s[k] > 0 for s in x):3} wins {sum(s[k] for s in x):+6.1f}R avg {sum(s[k] for s in x) / max(1, len(x)):+.2f}"
    g = [s for s in g if s[k] is not None]
    print(f"{n:44} {p(g)} | m1 {sum(s[k] for s in g if s['t'] < f.datetime(2026,10,28)):+6.1f} m2 {sum(s[k] for s in g if f.datetime(2026,10,28) <= s['t'] < f.CUTOFF):+6.1f} m3 {sum(s[k] for s in g if s['t'] >= f.CUTOFF):+6.1f}")


if __name__ == "__main__":
    A = load(); M = [s for s in A if s["setup"] == "MAIN" and abs(s["px"] - s["sl"]) <= 25]; V = [s for s in A if s["setup"] == "FVG" and 3 <= abs(s["px"] - s["sl"]) <= 25]
    u = lambda s: s["used"] is not None and s["used"] < .6
    v = lambda s: s["used"] is not None and s["used"] >= .6
    for n, g in (("MAIN taken", [s for s in M if s["taken"]]), ("MAIN not taken", [s for s in M if not s["taken"]])):
        show(n, g); show("   day range used < 60%", filter(u, g)); show("   day range used >= 60%", filter(v, g))
        for c in ((0, .4), (.4, .6), (.6, .8), (.8, 1), (1, 9)): show(f"      used {c}", [s for s in g if s["used"] is not None and c[0] <= s["used"] < c[1]])
        for z in ("Asia", "London", "NY"): show("   " + z, [s for s in g if s["ses"] == z]); show("      with room", [s for s in g if s["ses"] == z and u(s)])
    for k in ("major swing", "weak zone"):
        g = [s for s in M if s["skip"] == k]; show("MAIN " + k, g)
        for z in ("Asia", "London", "NY"): show("   " + z, [s for s in g if s["ses"] == z])
        show("   room", filter(u, g)); show("   no room", filter(v, g))
    old = lambda s: (s["t"] - s["zt"]).total_seconds() / 3600 > 72
    N = [s for s in M if not s["taken"]]
    show("not taken: slow sweep >2h", [s for s in N if s["bars"] > 24]); show("not taken: faster", [s for s in N if s["bars"] <= 24])
    show("not taken: zone >72h", [s for s in N if old(s)]); show("not taken: fresher", [s for s in N if not old(s)])
    for n, g in (("FVG taken", [s for s in V if s["taken"]]), ("FVG not taken", [s for s in V if not s["taken"]])):
        show(n, g); show("   day already ran its way (net>=.6)", [s for s in g if s["net"] is not None and s["net"] >= .6]); show("   else", [s for s in g if s["net"] is not None and s["net"] < .6])
    show("MAIN all signals, normal TP", M); show("MAIN all signals, TP x1.5", M, "R15"); show("  not taken, TP x1.5", N, "R15")
