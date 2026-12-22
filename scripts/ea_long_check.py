"""The EA as coded (no extra rules) on any candle set: MAIN and FVG, one open trade per setup. Weekly and safety pauses not included."""
import days as D, features as f
from collections import defaultdict
from idea_checks import load
from test_plan_v2 import p, one

if __name__ == "__main__":
    A = load(); d = lambda s: abs(s["px"] - s["sl"])
    M = [s for s in A if s["setup"] == "MAIN" and d(s) <= 25 and s["skip"] not in ("major swing", "weak zone")]
    F = [s for s in A if s["setup"] == "FVG" and 3 <= d(s) <= 25 and s["skip"] != "against 4H trend"]
    g = p("MAIN as coded", M); h = p("FVG as coded", F)
    for n, x in (("MAIN", g), ("FVG", h)):
        m = defaultdict(list)
        for s in x: m[f"{s['day']:%m}"].append(s["R"])
        print("  ", n, "by month", {k: (len(v), round(sum(v), 1)) for k, v in m.items()})
        r = [s["R"] for s in x]; a = sum(r) / len(r); sd = (sum((q - a) ** 2 for q in r) / (len(r) - 1)) ** .5; se = sd / len(r) ** .5
        print(f"   avg {a:+.2f}, likely true range {a - 2 * se:+.2f} to {a + 2 * se:+.2f}; without best 5 trades {sum(sorted(r)[:-5]):+.1f}R")
    for z in ("Asia", "London", "NY"): p("  MAIN " + z, [s for s in M if s["ses"] == z])
    p("  MAIN buys", [s for s in M if s["d"] > 0]); p("  MAIN sells", [s for s in M if s["d"] < 0])
    p("  MAIN zone over 72h", [s for s in M if (s["t"] - s["zt"]).total_seconds() > 72 * 3600]); p("  MAIN over 2h past zone", [s for s in M if s["bars"] > 24])
    for z in ("major swing", "weak zone"): p("  skipped: " + z, [s for s in A if s["setup"] == "MAIN" and d(s) <= 25 and s["skip"] == z])
    p("  FVG against 4H trend (skipped)", [s for s in A if s["setup"] == "FVG" and 3 <= d(s) <= 25 and s["skip"] == "against 4H trend"])
    e = [s for s in g if s["R15"] is not None]; print(f"  MAIN same trades: normal TP {sum(s['R'] for s in e):+.1f}R, TP 1.5x {sum(s['R15'] for s in e):+.1f}R")
