"""Runs the locked rules in docs/test_plan_v2.md on the older candles (Jan to Sep 2026).
GOLD_DATA=data/older GOLD_SPREAD=0.28 python3 scripts/test_plan_v2.py"""
import days as D, features as f
from collections import defaultdict
from datetime import datetime
from idea_checks import load


def one(g, k="R"):
    busy = datetime.min; o = []
    for s in sorted(g, key=lambda s: s["t"]):
        if s["t"] < busy: continue
        busy = s["end"] + f.M5; o.append(s)
    return o


def p(n, g):
    g = one(g); w = sum(s["R"] > 0 for s in g); t = sum(s["R"] for s in g); st = b = 0; cum = pk = dd = 0
    for s in g: st = st + 1 if s["R"] < 0 else 0; b = max(b, st); cum += s["R"]; pk = max(pk, cum); dd = max(dd, pk - cum)
    print(f"{n:40} {len(g):3} trades {w:3} wins {100 * w / max(1, len(g)):3.0f}% {t:+6.1f}R avg {t / max(1, len(g)):+.2f} | days {len({s['day'] for s in g})} losing streak {b} worst drop -{dd:.1f}R")
    return g


if __name__ == "__main__":
    warm = {q["d"] for q in D.build()[10:]}                    # needs 10 earlier days for the usual range
    A = [s for s in load() if s["setup"] == "MAIN" and abs(s["px"] - s["sl"]) <= 25 and s["used"] is not None and s["day"] in warm]
    fresh = lambda s: (s["t"] - s["zt"]).total_seconds() <= 72 * 3600
    NY = [s for s in A if s["ses"] == "NY" and fresh(s)]
    g = p("PLAN V2", [s for s in NY if s["used"] < .6])
    ok = len(g) >= 20 and sum(s["R"] > 0 for s in g) / len(g) >= .5 and sum(s["R"] for s in g) / len(g) >= .2
    print("RESULT:", "PASS" if ok else "FAIL", "(needs 20+ trades, 50%+ wins, +0.20R or better)\n")
    p("NY, day used 60% or more", [s for s in NY if s["used"] >= .6])
    p("v2, EA filters on", [s for s in NY if s["used"] < .6 and s["skip"] not in ("major swing", "weak zone")])
    for c in (.5, .7, .8): p(f"v2 with cut-off {c:.0%}", [s for s in NY if s["used"] < c])
    p("v2 buys", [s for s in NY if s["used"] < .6 and s["d"] > 0]); p("v2 sells", [s for s in NY if s["used"] < .6 and s["d"] < 0])
    for z in ("Asia", "London", "NY"): p("all MAIN " + z, [s for s in A if s["ses"] == z])
    p("EA MAIN as coded (all sessions)", [s for s in A if s["skip"] not in ("major swing", "weak zone")])
    m = defaultdict(list)
    for s in g: m[f"{s['day']:%b}"].append(s["R"])
    print("\nby month", {k: (len(v), sum(x > 0 for x in v), round(sum(v), 1)) for k, v in m.items()})
    for s in g: print("  ", f"{s['t'] + f.b.SAST:%a %d %b %H:%M}", "BUY " if s["d"] > 0 else "SELL", f"used {s['used']:.0%} sl {abs(s['px'] - s['sl']):.1f} atr {f.atr_h1(s['t']):.0f} {s['R']:+.2f}", s["skip"] if s["skip"] in ("major swing", "weak zone") else "")
