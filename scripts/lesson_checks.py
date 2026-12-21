"""Numbers behind docs/lessons.md. Months 1-2 only, copy trade #35 left out."""
import bisect
from datetime import datetime, timedelta
import features as f

ts = [t for t in f.features() if t["o"] < f.CUTOFF and t["n_"] != 35]
MID = datetime(2026, 10, 28)
main = [t for t in ts if t["setup"] == "MAIN"]; fvg = [t for t in ts if t["setup"] == "FVG"]


def line(name, g):
    def s(x): return f"{len(x):2} trades {sum(t['R'] > 0 for t in x):2} wins {sum(t['R'] for t in x):+6.2f}R"
    print(f"{name:34} {s(g)} | month1 {s([t for t in g if t['o'] < MID])} | month2 {s([t for t in g if t['o'] >= MID])}  #{','.join(str(t['n_']) for t in g)}")


def sim(t, slm=1.0, tpm=1.0, be=None):
    """Replay with another SL/TP size (x original) or a move to break-even at `be` R. SL counted first inside a candle."""
    d, e = t["d"], t["e"]; r = t["risk"] * slm; sl = e - d * r; tp = e + d * abs(t["tp"] - e) * tpm; moved = False
    i = bisect.bisect_left(f.mt, t["o"].replace(second=0))
    for x in f.m5[i:i + 288 * 6]:
        h, l = (x[2], x[3]) if d > 0 else (x[2] + f.SPR, x[3] + f.SPR)
        if (l <= sl) if d > 0 else (h >= sl): return (sl - e) * d / r
        if (h >= tp) if d > 0 else (l <= tp): return (tp - e) * d / r
        if be and not moved and ((h - e) if d > 0 else (e - l)) >= be * t["risk"]: sl, moved = e, True
    return (x[4] - e) * d / r


if __name__ == "__main__":
    line("all", ts)
    for k in ("NY", "London", "Asia"): line(k, [t for t in ts if t["ses"] == k])
    for k in ("NY", "London", "Asia"): line("MAIN " + k, [t for t in main if t["ses"] == k])
    for k in ("NY", "London", "Asia"): line("FVG " + k, [t for t in fvg if t["ses"] == k])
    for c in (12, 20, 24): line(f"MAIN slow sweep > {c} bars", [t for t in main if t["zone"]["bars"] > c]); line("   faster", [t for t in main if t["zone"]["bars"] <= c])
    for c in (48, 72): line(f"MAIN zone older {c}h", [t for t in main if t["zone"]["age"] > c]); line("   fresher", [t for t in main if t["zone"]["age"] <= c])
    for c in (1.0, 1.5, 1.7, 2.0): line(f"FVG 4h move > {c} avg 1H candles", [t for t in fvg if t["mom4h"] > c]); line("   calmer", [t for t in fvg if t["mom4h"] <= c])
    line("MAIN buy", [t for t in main if t["d"] > 0]); line("MAIN sell", [t for t in main if t["d"] < 0])
    for c in (.45, .6): line(f"MAIN SL < {c} ATR", [t for t in main if t["slatr"] < c]); line("   wider", [t for t in main if t["slatr"] >= c])
    line("bad: slow|old|stretched", [t for t in ts if (t["zone"] and (t["zone"]["bars"] > 24 or t["zone"]["age"] > 72)) or (t["setup"] == "FVG" and t["mom4h"] > 1.5)])
    line("rest", [t for t in ts if not ((t["zone"] and (t["zone"]["bars"] > 24 or t["zone"]["age"] > 72)) or (t["setup"] == "FVG" and t["mom4h"] > 1.5))])
    L = [t for t in ts if t["R"] < 0]
    q = [t for t in L if t["tp_after_h"] is not None]
    print(f"losses {len(L)}; price reached TP within 24h of the stop: {len(q)} #{[t['n_'] for t in q]}; went +1R first: {[t['n_'] for t in L if t['mfe'] >= 1]}")
    W = [t for t in ts if t["R"] > 0]
    print("winners: deepest drawdown before win", sorted(round(t["mae"], 2) for t in W))
    for nm, kw in (("as is", {}), ("SL x1.25", dict(slm=1.25)), ("SL x1.5", dict(slm=1.5)), ("SL x2", dict(slm=2)), ("BE at 1R", dict(be=1)), ("TP x0.75", dict(tpm=.75)), ("TP x1.25", dict(tpm=1.25)), ("TP x1.5", dict(tpm=1.5))):
        r = [sim(t, **kw) for t in ts]; a = [x for x, t in zip(r, ts) if t["o"] < MID]
        print(f"{nm:10} {sum(x > 0.01 for x in r)} wins  total {sum(r):+.2f}R  month1 {sum(a):+.2f} month2 {sum(r) - sum(a):+.2f}")
    print("\nBigger TP check")
    for m in (1.25, 1.5, 1.75, 2.0):
        r = [(t, sim(t, tpm=m)) for t in ts]
        print(f"TP x{m}: {sum(x > .01 for _, x in r)} wins {sum(x for _, x in r):+.2f}R  winners that would have turned to losers #{[t['n_'] for t, x in r if t['R'] > 0 and x < 0]}")
    # the bigger TP holds longer, so the EA (1 open trade per setup) would miss some later trades
    for m in (1.0, 1.5):
        tot = 0; n = 0; busy = {}; miss = []
        for t in ts:
            if busy.get(t["setup"], datetime.min) > t["o"]: miss.append(t["n_"]); continue
            tot += sim(t, tpm=m); n += 1
            d, e = t["d"], t["e"]; tp = e + d * abs(t["tp"] - e) * m; i = bisect.bisect_left(f.mt, t["o"].replace(second=0))
            for x in f.m5[i:i + 288 * 6]:
                h, l = (x[2], x[3]) if d > 0 else (x[2] + f.SPR, x[3] + f.SPR)
                if ((l <= t["sl"] or h >= tp) if d > 0 else (h >= t["sl"] or l <= tp)): break
            busy[t["setup"]] = x[0]
        print(f"TP x{m}, one trade per setup: {n} trades {tot:+.2f}R, missed #{miss}")
