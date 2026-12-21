"""Stress test of the main idea: MAIN + NY + day has used little of its usual range. One open trade at a time."""
import days as D, features as f
from idea_checks import load, outcome
from datetime import datetime, timedelta


def one_at_a_time(g, k="R"):
    busy = datetime.min; o = []
    for s in sorted(g, key=lambda s: s["t"]):
        if s[k] is None or s["t"] < busy: continue
        busy = s["end" if k == "R" else "end15"]; o.append(s)
    return o


def p(n, g, k="R"):
    g = one_at_a_time(g, k); a = [[s for s in g if lo <= s["t"] < hi] for lo, hi in ((datetime(2026,9,1), datetime(2026,10,28)), (datetime(2026,10,28), f.CUTOFF), (f.CUTOFF, datetime(2027,1,1)))]
    st = b = 0
    for s in g: st = st + 1 if s[k] < 0 else 0; b = max(b, st)
    print(f"{n:42} {len(g):3} trades {sum(s[k] > 0 for s in g):3} wins {sum(s[k] for s in g):+6.1f}R avg {sum(s[k] for s in g) / max(1, len(g)):+.2f} days {len({s['day'] for s in g}):2} streak {b} | " + "  ".join(f"{len(x)}/{sum(s[k] > 0 for s in x)} {sum(s[k] for s in x):+.1f}" for x in a))
    return g


if __name__ == "__main__":
    A = load(); days = D.build(); first = days[0]["d"]
    rng = {q["d"]: [x["r"] for x in days[:i]] for i, q in enumerate(days)}
    M = [s for s in A if s["setup"] == "MAIN" and abs(s["px"] - s["sl"]) <= 25 and s["day"] != first and s["used"] is not None]
    for s in M: s["r"] = s["used"] * next(q["avg"] for q in days if q["d"] == s["day"])
    NY = [s for s in M if s["ses"] == "NY"]; ok = [s for s in M if s["skip"] not in ("major swing", "weak zone")]
    p("all MAIN signals, any filter", M); p("EA filters on", ok); p("NY, any filter", NY); p("NY, EA filters on", [s for s in ok if s["ses"] == "NY"])
    for lb in (5, 10, 20):
        for c in (.5, .55, .6, .65, .7, .8):
            use = lambda s: s["r"] / (sum(rng[s["day"]][-lb:]) / len(rng[s["day"]][-lb:]))
            p(f"NY used < {c:.2f} of last {lb} days", [s for s in NY if use(s) < c])
    R = [s for s in NY if s["used"] < .6]; g = p("CHOSEN: NY < 60%, any filter", R)
    p("  with EA filters on", [s for s in R if s in ok]); p("  only signals EA skipped/missed", [s for s in R if not s["taken"]]); p("  TP x1.5", R, "R15")
    p("  buys", [s for s in R if s["d"] > 0]); p("  sells", [s for s in R if s["d"] < 0])
    p("NY >= 60%", [s for s in NY if s["used"] >= .6]); p("Asia < 60%", [s for s in M if s["ses"] == "Asia" and s["used"] < .6]); p("London < 60%", [s for s in M if s["ses"] == "London" and s["used"] < .6])
    print("quiet days that reached NY with < 60% used:", sum(1 for q in days[1:] if (lambda c: c and (max(x[2] for x in c) - min(x[3] for x in c)) / q["avg"] < .6)([x for x in q["c"] if f.b.session(x[0]) != "NY" and x[0] < next((y[0] for y in q["c"] if f.b.session(y[0]) == "NY"), x[0])])), "of", len(days) - 1)
    for s in g: print("  ", f"{s['t'] + f.b.SAST:%a %d %b %H:%M}", "BUY" if s["d"] > 0 else "SELL", f"used {s['used']:.0%} sl {abs(s['px']-s['sl']):.1f} {s['R']:+.2f}", ("#%d" % s["trade"]["n_"]) if s["taken"] else s["skip"])
